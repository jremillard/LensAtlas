"""Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (87.97, 104.397386),
    2: (29.93, 127.584423),
    3: (3.21, 146.143189),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (117.008, 5.13, 1.66892),  # 1
        (58.976, 24.68, None),
        (-301.507, 4.36, 1.51633),
        (284.051, 2.3, None),
        (89.933, 7.97, 1.7552),  # 5
        (154.755, d6, None),
        (126.296, 7.67, 1.6968),
        (-641.638, 0.26, None),
        (58.172, 8.83, 1.60311),
        (186.65, 5.9, None),  # 10
        (71.955, 8.04, 1.60311),
        (105.556, 2.69, None),
        (1604.26, 6.32, 1.80518),
        (43.765, 19.03, None),
        (265.422, 6.79, 1.63636),  # 15
        (-123.904, d16, None),  # 16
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
print(json.dumps(out))
