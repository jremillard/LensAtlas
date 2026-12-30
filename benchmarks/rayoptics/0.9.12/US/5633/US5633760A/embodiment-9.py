"""Zoom lens, 7 elements, 28.388 to 54.875 mm, f/4 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.2468, 7.162197),
    2: (6.3948, 20.986227),
    3: (2.6274, 38.189442),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.989e-05, -1.043e-09, -1.19e-08, 1.632e-10),
    11: (0.0, 6.652e-06, -9.996e-08, -8.917e-10, 2.542e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-44.4733, 1.507, 1.77279),  # 1
        (39.5118, 3.1395, None),
        (17.6256, 3.3907, 1.64831),
        (-45.7168, 1.0046, None),
        (-13.8657, 1.507, 1.80384),  # 5
        (23.9837, 3.3907, 1.51823),
        (-12.3057, 0.2512, None),
        (28.7016, 2.7628, 1.5186),
        (-24.1907, 1.7171, None),
        (0.0, d10, None),  # 10
        (-23.2902, 3.0139, 1.7424),
        (-16.5211, 5.2744, None),
        (-11.6765, 1.507, 1.7481),
        (-95.1569, d14, None),  # 14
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
