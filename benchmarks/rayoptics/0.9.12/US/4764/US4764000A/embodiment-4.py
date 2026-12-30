"""Camera lens, 10 elements, 100 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d20
    1: (1e10, 5.0, 26.0, 54.945464),
    2: (258.8, 22.11, 18.39, 83.460305),
    3: (158.1, 28.32, 2.68, 127.772008),
}


def rows(d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-513.595, 3.3, 1.5168),  # 1
        (-111.804, 0.15, None),
        (43.817, 3.8, 1.7725),
        (115.1, 0.15, None),
        (29.711, 5.4, 1.7725),  # 5
        (139.24, 0.35, None),
        (167.034, 2.5, 1.74),
        (21.624, d8, None),
        (441.998, 1.8, 1.6968),
        (59.565, 7.5, None),  # 10
        (-33.399, 3.5, 1.834),
        (-29.518, 1.2, None),
        (-33.154, 3.0, 1.5168),
        (-50.144, d14, None),
        (-22.524, 2.5, 1.80741),  # 15
        (-32.459, 0.15, None),
        (-70.342, 3.7, 1.5168),
        (-28.879, 0.15, None),
        (132.768, 3.2, 1.5168),
        (-123.724, d20, None),  # 20
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
