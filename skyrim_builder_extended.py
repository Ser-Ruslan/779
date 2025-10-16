from skyrim_texts_extended import SkyrimTextResources

class SkyrimBuildBuilder:
    def __init__(self):
        self.texts = SkyrimTextResources()
    
    def build_character(self, answers):
        build_type = self.determine_build(answers)
        build_info = self.texts.get_build_info(build_type)
        
        return {
            'build_type': build_info['build_type'],
            'primary_weapon': build_info['primary_weapon'],
            'armor_type': build_info['armor_type'],
            'description': build_info['description'],
            'key_skills': build_info['key_skills'],
            'development': build_info['development'],
            'strengths': build_info['strengths'],
            'weaknesses': build_info['weaknesses']
        }
    
    def determine_build(self, answers):
        build_scores = {
            'stealth_archer': 0,
            'conjuration_archer': 0,
            'battle_mage': 0,
            'necromancer_archer': 0,
            'spellsword': 0,
            'pure_mage': 0,
            'paladin': 0,
            'nightblade': 0,
            'ranger': 0,
            'shaman': 0,
            'arcanist': 0,
            'shadow_hunter': 0,
            'druid': 0,
            'witch_hunter': 0
        }
        
        # Вопрос 1: Стиль боя
        combat_style = answers['combat_style']
        if combat_style == "Ближний бой (мечи, топоры, булавы)":
            build_scores['battle_mage'] += 2
            build_scores['paladin'] += 2
            build_scores['spellsword'] += 1
        elif combat_style == "Дальний бой (луки, арбалеты)":
            build_scores['stealth_archer'] += 2
            build_scores['conjuration_archer'] += 2
            build_scores['ranger'] += 2
            build_scores['shadow_hunter'] += 1
            build_scores['witch_hunter'] += 1
        elif combat_style == "Магический бой (заклинания разрушения)":
            build_scores['pure_mage'] += 2
            build_scores['battle_mage'] += 1
            build_scores['arcanist'] += 1
        elif combat_style == "Скрытный бой (скрытность, кинжалы)":
            build_scores['nightblade'] += 2
            build_scores['stealth_archer'] += 1
        elif combat_style == "Призыв существ и поддержка":
            build_scores['conjuration_archer'] += 2
            build_scores['necromancer_archer'] += 2
            build_scores['druid'] += 2
            build_scores['shaman'] += 1
        elif combat_style == "Гибридный стиль (оружие + магия)":
            build_scores['spellsword'] += 2
            build_scores['battle_mage'] += 1
            build_scores['witch_hunter'] += 1
        
        # Вопрос 2: Отношение к магии
        magic_usage = answers['magic_usage']
        if magic_usage == "Использую активно во всех ситуациях":
            build_scores['pure_mage'] += 2
            build_scores['arcanist'] += 2
            build_scores['battle_mage'] += 1
        elif magic_usage == "Использую только для поддержки и усиления":
            build_scores['paladin'] += 2
            build_scores['spellsword'] += 1
            build_scores['druid'] += 1
        elif magic_usage == "Практически не использую, предпочитаю оружие":
            build_scores['stealth_archer'] += 2
            build_scores['ranger'] += 2
        elif magic_usage == "Использую ситуационно, в зависимости от обстоятельств":
            build_scores['spellsword'] += 2
            build_scores['witch_hunter'] += 1
            build_scores['shadow_hunter'] += 1
        elif magic_usage == "Специализируюсь на одной школе магии":
            build_scores['nightblade'] += 2
            build_scores['conjuration_archer'] += 1
            build_scores['necromancer_archer'] += 1
        elif magic_usage == "Ненавижу магию, полагаюсь только на физическую силу":
            build_scores['stealth_archer'] += 1
            build_scores['ranger'] += 1
        
        # Вопрос 3: Стиль игры
        playstyle = answers['playstyle']
        if playstyle == "Агрессивный напор и прямой бой":
            build_scores['battle_mage'] += 2
            build_scores['paladin'] += 1
            build_scores['shaman'] += 1
        elif playstyle == "Тактический подход и планирование":
            build_scores['stealth_archer'] += 2
            build_scores['conjuration_archer'] += 1
            build_scores['witch_hunter'] += 1
        elif playstyle == "Скрытность и хитрость":
            build_scores['nightblade'] += 2
            build_scores['stealth_archer'] += 1
            build_scores['shadow_hunter'] += 1
        elif playstyle == "Универсальность и адаптация":
            build_scores['spellsword'] += 2
            build_scores['ranger'] += 1
            build_scores['battle_mage'] += 1
        elif playstyle == "Поддержка союзников и командная работа":
            build_scores['druid'] += 2
            build_scores['paladin'] += 1
            build_scores['shaman'] += 1
        elif playstyle == "Исследование и избегание конфликтов":
            build_scores['arcanist'] += 2
            build_scores['druid'] += 1
        
        # Вопрос 4: Фокус персонажа
        focus = answers['character_focus']
        if focus == "Сила и выносливость":
            build_scores['paladin'] += 2
            build_scores['battle_mage'] += 1
            build_scores['shaman'] += 1
        elif focus == "Ловкость и скорость":
            build_scores['stealth_archer'] += 2
            build_scores['ranger'] += 2
            build_scores['nightblade'] += 1
        elif focus == "Магия и знания":
            build_scores['pure_mage'] += 2
            build_scores['arcanist'] += 2
            build_scores['conjuration_archer'] += 1
        elif focus == "Баланс всех характеристик":
            build_scores['spellsword'] += 2
            build_scores['witch_hunter'] += 1
            build_scores['shadow_hunter'] += 1
        elif focus == "Харизма и красноречие":
            build_scores['nightblade'] += 1
            build_scores['druid'] += 1
        elif focus == "Выживание и самодостаточность":
            build_scores['ranger'] += 2
            build_scores['druid'] += 1
            build_scores['shaman'] += 1
        
        # Вопрос 5: Использование призыва существ
        summoning = answers['summoning']
        if summoning == "Активно призываю существ в каждом бою":
            build_scores['conjuration_archer'] += 3
            build_scores['necromancer_archer'] += 3
            build_scores['druid'] += 2
        elif summoning == "Призываю только для тактического преимущества":
            build_scores['battle_mage'] += 2
            build_scores['spellsword'] += 1
            build_scores['witch_hunter'] += 1
        elif summoning == "Использую призыв для отвлечения внимания":
            build_scores['shadow_hunter'] += 2
            build_scores['stealth_archer'] += 1
        elif summoning == "Предпочитаю сражаться самостоятельно":
            build_scores['pure_mage'] += 1
            build_scores['ranger'] += 1
            build_scores['paladin'] += 1
        elif summoning == "Специализируюсь на нежити и некромантии":
            build_scores['necromancer_archer'] += 3
            build_scores['conjuration_archer'] += 2
        elif summoning == "Призываю только в крайних случаях":
            build_scores['stealth_archer'] += 1
            build_scores['ranger'] += 1
        
        # Вопрос 6: Тип брони
        armor = answers['armor']
        if armor == "Тяжелая броня (максимальная защита)":
            build_scores['paladin'] += 2
            build_scores['battle_mage'] += 2
            build_scores['shaman'] += 1
        elif armor == "Легкая броня (мобильность и скрытность)":
            build_scores['stealth_archer'] += 2
            build_scores['ranger'] += 2
            build_scores['nightblade'] += 2
            build_scores['shadow_hunter'] += 1
        elif armor == "Средняя броня (баланс защиты и подвижности)":
            build_scores['spellsword'] += 2
            build_scores['witch_hunter'] += 2
            build_scores['conjuration_archer'] += 1
        elif armor == "Магические одежды (бонусы к магии)":
            build_scores['pure_mage'] += 2
            build_scores['arcanist'] += 2
            build_scores['druid'] += 1
        elif armor == "Смешанный стиль (разные типы для ситуаций)":
            build_scores['spellsword'] += 1
            build_scores['battle_mage'] += 1
            build_scores['witch_hunter'] += 1
        elif armor == "Броня с особыми свойствами (зачарованная)":
            build_scores['arcanist'] += 2
            build_scores['necromancer_archer'] += 1
        
        return max(build_scores.items(), key=lambda x: x[1])[0]