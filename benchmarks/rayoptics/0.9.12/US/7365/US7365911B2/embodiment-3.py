"""Zoom lens, 12 elements, 6.49 to 43.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d28
    1: (0.7, 15.125, 7.565, 4.389, 4.119, 0.619437),
    2: (6.979, 8.847, 2.005, 5.2, 8.868, 0.573704),
    3: (12.925, 2.9, 0.7, 2.0, 13.373, 0.572585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -8.8187e-05, 8.2927e-08, 2.3552e-08, -9.9797e-10, 0.0),
    20: (0.0, 0.00044347, -3.5531e-06, 6.2481e-07, -1.8157e-08, 0.0),
    21: (0.0, 0.00033858, -2.9803e-05, 1.8591e-06, -3.81e-08, 0.0),
    22: (0.0, 0.00061105, -4.8552e-05, 3.9142e-06, -9.5812e-08, 0.0),
    23: (0.0, -0.00037916, 8.4644e-05, -5.7995e-06, 2.1518e-07, -5.3338e-09),
    24: (0.0, -0.00071053, 0.00010583, -5.1279e-06, 9.4446e-08, -1.9095e-09),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (130.695, 0.6, 1.84666),  # 1
        (17.724, 1.98, None),
        (0.0, 11.92, 1.90366),
        (0.0, 0.2, None),
        (91.833, 1.87, 1.497),  # 5
        (-21.652, 0.2, None),
        (17.995, 1.92, 1.72916),
        (-559.659, d8, None),
        (-59.282, 0.55, 1.883),
        (9.674, 1.08, None),  # 10
        (-13.806, 0.5, 1.72916),
        (9.701, 1.28, 1.92286),
        (369.171, d13, None),
        (0.0, 0.6, None),
        (12.641, 1.48, 1.58313),  # 15
        (48.845, d16, None),
        (9.445, 1.3, 1.48749),
        (16.303, 4.49, 1.84666),
        (6.6, 4.12, 1.58313),
        (-27.769, d20, None),  # 20
        (90.844, 2.5, 1.607),
        (10.739, d22, None),
        (49.869, 1.87, 1.53175),
        (-16.489, 0.7, None),
        (0.0, 0.5, 1.5488),  # 25
        (0.0, 1.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, d28, None),  # 28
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
