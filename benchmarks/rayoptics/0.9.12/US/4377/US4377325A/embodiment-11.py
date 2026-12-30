"""Zoom lens, 9 elements, 102.43 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (5.723, 40.817, 5.099, 105.223121),
    2: (26.045, 20.495, 25.421, 105.132296),
    3: (40.64, 5.9, 40.016, 105.000434),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (96.385, 8.12, 1.6935),  # 1
        (-147.812, 2.54, 1.68893),
        (265.59, d3, None),
        (-89.008, 2.01, 1.72),
        (32.669, 5.13, 1.80518),  # 5
        (94.807, d6, None),
        (65.425, 1.46, 1.78472),
        (37.457, 9.35, 1.51112),
        (-70.214, d9, None),
        (65.873, 4.69, 1.6935),  # 10
        (-155.394, 6.72, None),
        (-43.123, 1.57, 1.56444),
        (68.728, 5.44, None),
        (-36.524, 5.19, 1.72),
        (-29.335, d15, None),  # 15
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
