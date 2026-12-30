"""Telephoto lens, 9 elements, 105.187 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d17
    1: (1e10, 14.4023, 4.8129, 42.34549),
    2: (265.1865, 21.0977, 31.0537, 42.344652),
}


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (107.669, 4.15, 1.76684),  # 1
        (-533.176, 0.7, None),
        (29.357, 6.7, 1.79668),
        (84.686, 2.05, None),
        (204.175, 3.3, 1.7552),  # 5
        (23.623, d6, None),
        (-82.105, 2.3, 1.7552),
        (26.484, 9.1, 1.76684),
        (-64.715, 3.0, None),
        (-7971.249, 4.3, 1.713),  # 10
        (-84.941, d11, None),
        (-822.692, 4.0, 1.59507),
        (-35.108, 2.0, None),
        (-32.776, 1.8, 1.79668),
        (51.278, 1.8, None),  # 15
        (43.213, 5.0, 1.59507),
        (168888.708, d17, None),  # 17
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
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
