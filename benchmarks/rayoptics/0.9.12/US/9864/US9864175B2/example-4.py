"""Projection zoom lens, 14 elements, 5.76 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d2, d14, d20, d31
    1: (18.53, 3.08, 3.08, 0.05051615),
    2: (18.62, 3.57, 2.63, 0.06313382),
    3: (18.46, 2.57, 3.52, 0.03913243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 1.281e-05, -5.1982e-09, 5.9241e-14, 1.2162e-15, -4.8629e-19, 6.1699e-23, 2.3209e-28, -1.1098e-32, 4.3389e-37),
    2: (-3.12165, -4.0251e-06, 3.6968e-08, -3.5711e-11, 3.095e-14, -6.0908e-17, 6.9096e-20, -1.3167e-23, 5.5731e-28, -6.3918e-31),
    5: (0.0, 5.8202e-06, 8.4213e-10, -1.1566e-11, -5.8637e-15, 4.5402e-19, 3.8288e-20, -6.4634e-24, 1.8921e-26, 6.4402e-29),
    6: (0.00514, 2.1932e-05, -6.6623e-08, -6.0674e-11, -1.2043e-13, 4.7866e-19, 1.1046e-18, -3.1087e-22, 5.0634e-24, -2.8765e-26),
    28: (-0.77486, -2.1346e-05, 1.3529e-07, 5.1247e-10, -7.8957e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    29: (-1.26874, 2.736e-05, 3.5248e-07, -1.2711e-09, 1.6851e-11, -8.4319e-16, 4.015e-21, -1.172e-25, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d14, d20, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-61.084, 6.5, 1.5247),  # 1
        (57.051, d2, None),
        (47.458, 1.7, 2.0027),
        (30.916, 2.7, None),
        (39.282, 1.7, 1.5247),  # 5
        (19.17, 17.3, None),
        (-58.173, 5.3, 1.7725),
        (-113.485, 0.4, None),
        (253.356, 3.0, 1.699),
        (-483.494, 1.3, None),  # 10
        (-129.133, 9.6, 1.7445),
        (33.823, 2.5, None),
        (31.447, 15.0, 1.705),
        (-127.815, d14, None),
        (25.905, 1.8, 1.7725),  # 15
        (16.197, 2.3, None),
        (30.655, 8.2, 1.7635),
        (-300.662, 1.4, None),
        (-33.969, 9.4, 1.497),
        (-24.851, d20, None),  # 20
        (0.0, 4.0, None),
        (-22.063, 1.5, 1.834),
        (1149.974, 0.3, None),
        (19.201, 4.7, 1.497),
        (-34.92, 0.3, None),  # 25
        (37.685, 1.5, 1.9229),
        (18.424, 0.3, None),
        (17.061, 6.4, 1.4875),
        (-20.6, 24.0, None),
        (0.0, 1.1, 1.516798),  # 30
        (0.0, d31, None),  # 31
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
