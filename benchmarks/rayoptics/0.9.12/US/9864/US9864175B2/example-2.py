"""Projection zoom lens, 14 elements, 5.76 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22  # not given in the patent
EPD = 0.28  # no value depends on it

POSITIONS = {  # d14, d20, d31
    1: (3.08, 3.07, 0.03161192),
    2: (3.73, 2.45, 0.04636397),
    3: (2.59, 3.52, 0.01761566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 1.2811e-05, -5.1982e-09, 5.9241e-14, 1.2162e-15, -4.8629e-19, 6.1699e-23, 2.323e-28, -1.0977e-32, 4.6753e-37),
    2: (-3.10576, -4.0193e-06, 3.6969e-08, -3.5718e-11, 3.0939e-14, -6.0915e-17, 6.9092e-20, -1.3168e-23, 5.5709e-28, -6.415e-31),
    5: (0.0, 5.8201e-06, 8.4284e-10, -1.156e-11, -5.8624e-15, 4.548e-19, 3.8289e-20, -6.4619e-24, 1.8923e-26, 6.4406e-29),
    6: (0.00514, 2.1932e-05, -6.6624e-08, -6.0678e-11, -1.2044e-13, 4.6313e-19, 1.1046e-18, -3.104e-22, 5.0674e-24, -2.8737e-26),
    28: (-0.77497, -2.1349e-05, 1.3518e-07, 5.1115e-10, -7.896e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    29: (-1.26823, 2.7354e-05, 3.5249e-07, -1.2703e-09, 1.6861e-11, -8.4323e-16, 4.0149e-21, -1.172e-25, 0.0, 0.0),
}  # fmt: skip


def rows(d14, d20, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-61.085, 6.5, 1.5247),  # 1
        (57.124, 18.5, None),
        (47.458, 1.7, 2.0027),
        (30.916, 2.7, None),
        (39.283, 1.7, 1.5247),  # 5
        (19.17, 17.3, None),
        (-58.17, 5.3, 1.7725),
        (-113.473, 0.4, None),
        (253.543, 3.1, 1.699),
        (-483.145, 1.4, None),  # 10
        (-129.073, 9.6, 1.7445),
        (33.83, 2.5, None),
        (31.452, 15.0, 1.705),
        (-127.784, d14, None),
        (25.905, 1.8, 1.7725),  # 15
        (16.198, 2.3, None),
        (30.661, 8.2, 1.7635),
        (-300.303, 1.4, None),
        (-33.951, 9.4, 1.497),
        (-24.841, d20, None),  # 20
        (0.0, 4.0, None),
        (-22.062, 1.5, 1.834),
        (1150.327, 0.3, None),
        (19.202, 4.7, 1.497),
        (-34.923, 0.3, None),  # 25
        (37.679, 1.5, 1.9229),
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
