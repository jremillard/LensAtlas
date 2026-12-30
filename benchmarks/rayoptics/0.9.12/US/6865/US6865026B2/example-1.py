"""Zoom lens, 5 elements, 5.953 to 12.014 mm, f/2.88 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (9.19, 1.0, 0.83),
    2: (5.25, 5.52, 0.24),
    3: (0.71, 10.02, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00014702, -1.59222e-06, -6.66878e-09),
    8: (0.0, -0.000694821, -2.86561e-05, -4.95151e-06),
    10: (0.0, -0.00319713, 8.56764e-05, 5.81075e-06),
    11: (0.0, -0.00577833, 8.21103e-05, -8.65867e-06),
    13: (0.0, 0.00134319, -2.07768e-05, 4.03234e-07),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-68.745, 1.0, 1.497),  # 1
        (9.526, 2.15, None),
        (0.0, 12.5, 1.7859),
        (0.0, 0.1, None),
        (15.276, 1.46, 1.84666),  # 5
        (16.094, d6, None),
        (0.0, 0.5, None),
        (8.164, 4.57, 1.72916),
        (-6.072, 0.1, None),
        (-45.541, 2.87, 1.6727),  # 10
        (3.363, d11, None),
        (13.441, 4.77, 1.48749),
        (-6.927, d13, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 0.99, None),  # 17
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
