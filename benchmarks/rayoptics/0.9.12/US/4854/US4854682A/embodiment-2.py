"""Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d25
    1: (2.666, 17.925, 10.00058),
    2: (10.936, 9.655, 28.38488),
    3: (17.317, 3.274, 56.59775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 5.0346e-08, 7.7315e-09, -2.028e-11, -3.709e-12),
}  # fmt: skip


def rows(d6, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (253.2521, 1.3, 1.834),  # 1
        (30.0031, 1.1496, None),
        (39.9451, 3.7019, 1.618),
        (158.5374, 0.5624, None),
        (28.688, 5.0515, 1.54771),  # 5
        (-87.2809, d6, None),
        (-31.688, 1.473, 1.7725),
        (25.9508, 0.7685, None),
        (33.7653, 2.4276, 1.80518),
        (-162.8684, 1.9938, None),  # 10
        (590.5099, 1.9326, 1.49216),
        (626.99, 4.7004, None),
        (0.0, 3.5763, None),
        (-261.7556, 2.8464, 1.64769),
        (-32.86, 0.4572, None),  # 15
        (36.3861, 4.4576, 1.61484),
        (-35.1234, 1.1261, None),
        (-22.1084, 1.5527, 1.74),
        (29.9068, 0.864, None),
        (39.972, 4.346, 1.603),  # 20
        (-20.6703, d21, None),
        (-29.7725, 3.8438, 1.7847),
        (-17.8475, 1.7044, None),
        (-17.0271, 2.0, 1.7725),
        (137.0348, d25, None),  # 25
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
