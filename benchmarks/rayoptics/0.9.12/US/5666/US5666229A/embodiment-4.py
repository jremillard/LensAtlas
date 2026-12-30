"""Zoom lens for a compact camera, 10 elements, 38.6 to 110.5 mm, f/3.9 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11, d14, d20
    1: (2.2205, 4.1854, 3.8371, 16.3596, 9.4369),
    2: (9.1257, 3.1234, 4.8531, 9.4545, 24.6236),
    3: (15.4425, 1.8675, 6.1089, 3.1378, 51.6241),
}


def rows(d4, d9, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (30.9859, 1.507, 1.80518),  # 1
        (20.1446, 0.628, None),
        (19.4694, 4.144, 1.5168),
        (-164.8769, d4, None),
        (-24.9301, 1.256, 1.79668),  # 5
        (14.1751, 0.628, None),
        (15.148, 2.386, 1.80518),
        (87.3709, 1.256, None),
        (0.0, d9, None),
        (217.2342, 2.512, 1.77279),  # 10
        (-36.1502, d11, None),
        (59.3532, 4.395, 1.5186),
        (-10.1461, 1.507, 1.80518),
        (-17.1456, d14, None),
        (-46.1922, 3.14, 1.80518),  # 15
        (-20.0451, 0.251, None),
        (-29.922, 1.381, 1.84042),
        (-59.5239, 3.893, None),
        (-16.177, 1.507, 1.77279),
        (-12191.7519, d20, None),  # 20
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
