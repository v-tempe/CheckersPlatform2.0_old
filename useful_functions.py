def replace_all_punc(s):
    pm_set = {".", ",", ":", "?", "!", "(", ")", "\n"}
    for pm in pm_set:
        s = s.replace(pm, "")
    return s
# на будущее: сделать возможность указывать, какие именно символы не нужно удалять


def all_punc_to_whitespases(s):
    pm_set = {".", ",", ":", "?", "!", "(", ")", "\n"}
    for pm in pm_set:
        s = s.replace(pm, " ")
    return s


def yes_or_no(p_bool):
    return "YES" if p_bool else "NO"
