"""Zoom lens, 8 elements, 5.06 to 24.29 mm, f/3.11 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16
    1: (0.72, 11.25, 2.79, 2.84),
    2: (4.72, 4.14, 7.94, 2.99),
    3: (12.77, 0.96, 9.79, 3.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.36696e-21, -2.82322e-07, -3.32314e-09, 9.80939e-11),
    2: (0.0, 2.03046e-05, -8.63339e-07, 1.39119e-08, -2.72606e-11),
    3: (0.0, 0.000145879, -7.06884e-06, 1.23121e-07, -5.62979e-10),
    4: (0.0, -5.29316e-05, 3.56817e-06, -1.11723e-06, 1.49013e-08),
    8: (-3.68, -0.000243119, 1.50423e-06, -8.73464e-08, 2.80319e-09),
    10: (0.0, -0.00077723, 1.47499e-05, -1.23145e-06, 1.55776e-07),
    11: (0.0, 0.000635918, 3.49158e-05, -2.9152e-06, 2.80196e-07),
    15: (0.0, 4.02871e-05, 1.18379e-05, -4.0896e-07, 5.70846e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (15.057, 3.36, 1.43875),  # 1
        (16740.605, d2, None),
        (-109.482, 0.82, 1.883),
        (5.865, 2.48, None),
        (29.434, 2.25, 1.94595),  # 5
        (-21.699, 0.26, None),
        (-15.455, 0.7, 1.883),
        (61494.611, d8, None),
        (0.0, 0.1, None),
        (5.519, 2.7, 1.58913),  # 10
        (-12.178, 0.1, None),
        (4.874, 1.36, 1.59201),
        (9.784, 0.8, 2.0017),
        (3.227, d14, None),
        (-455.052, 2.04, 2.0017),  # 15
        (-15.796, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 20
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
