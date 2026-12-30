"""Telephoto lens, 8 elements, 174.79 to 200.005 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d16
    1: (1e10, 26.24, 14.69, 62.94933),
    2: (2049.8, 16.3, 24.63, 62.94908),
}


def rows(d5, d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (96.536, 3.0, 1.755),  # 1
        (55.627, 9.3, 1.518),
        (-1716.968, 0.2, None),
        (61.093, 6.2, 1.518),
        (166.627, d5, None),  # 5
        (95.862, 5.7, 1.518),
        (-372.234, 2.5, 1.755),
        (459.365, d8, None),
        (0.0, 1.3, None),
        (-1706.445, 2.5, 1.743),  # 10
        (34.251, 2.56, None),
        (-138.575, 2.0, 1.658),
        (15.561, 8.0, 1.667),
        (-62.828, 2.8, None),
        (0.0, 20.0, 1.517),  # 15
        (0.0, d16, None),  # 16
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
out["m_near"] = magnification(lens)
print(json.dumps(out))
