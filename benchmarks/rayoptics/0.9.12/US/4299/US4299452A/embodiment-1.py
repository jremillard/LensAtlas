"""Zoom lens, 8 elements, 100 to 190.3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (84.69, 121.7459),
    2: (26.12, 155.5874),
    3: (1.32, 182.8535),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (101.799, 5.0, 1.65844),  # 1
        (58.7639, 20.95, None),
        (-2567.561, 3.61, 1.65844),
        (109.0964, 12.06, None),
        (90.9147, 9.36, 1.7552),  # 5
        (185.0424, d6, None),
        (107.2556, 8.17, 1.60311),
        (-1095.825, 0.42, None),
        (66.0308, 8.51, 1.60311),
        (180.8917, 6.67, None),  # 10
        (83.1661, 12.61, 1.60311),
        (139.4522, 2.68, None),
        (-463.8195, 5.12, 1.80518),
        (50.2922, 13.26, None),
        (219.199, 8.83, 1.63636),  # 15
        (-100.9856, d16, None),  # 16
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
