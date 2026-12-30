"""Projection system with a curved mirror, 10 lenses, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d15, d17, d19, d20
    1: (18.194, 4.252, 113.0, -376.756),
    2: (17.835, 4.249, 113.363, -305.433),
    3: (18.556, 4.26, 112.631, -503.842),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    14: (2.33407, -4.4759e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (1.23752, -2.2674e-05, 1.0675e-07, 6.8553e-09, 0.0, 0.0, 0.0),
    16: (0.0, -4.6664e-05, 2.7283e-07, -3.5462e-09, 2.5965e-12, 0.0, 0.0),
    17: (0.0, 0.00011546, 3.4973e-07, -6.3042e-09, 1.2651e-11, 0.0, 0.0),
    18: (-89.0, 8.4106e-05, -2.006e-07, 6.7402e-10, -3.3643e-12, 0.0, 0.0),
    19: (-0.14237, -0.00012854, 4.2684e-07, -1.1337e-09, -2.2743e-13, 0.0, 0.0),
    20: (-0.80452, 3.5649e-06, -2.641e-09, 2.3227e-12, -1.4153e-15, 4.8696e-19, -6.9656e-23),
}  # fmt: skip


def rows(d15, d17, d19, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 22.92, 1.51633),  # 1
        (0.0, 1.0, None),
        (826.547, 4.793, 1.92286),
        (-32.098, 0.15, None),
        (18.689, 6.0, 1.757),  # 5
        (-753.54, 1.0, 1.92286),
        (19.533, 4.0, 1.51633),
        (92.555, 1.669, None),
        (12.438, 5.0, 1.48749),
        (-20.781, 1.0, 2.001),  # 10
        (7.53, 3.5, 1.53172),
        (90.116, 0.626, None),
        (0.0, 4.0, None),
        (-18.968, 2.0, 1.92286),
        (-12.388, d15, None),  # 15
        (15.653, 4.034, 1.53116),
        (84.941, d17, None),
        (-5291.749, 1.8, 1.53116),
        (17.902, d19, None),
        (-32.63, d20, "mirror"),  # 20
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
