"""Zoom lens, 5 elements, 3.1 to 8.9 mm, f/1.94 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (8.32, 0.8, 0.2491226),
    2: (2.86, 3.45, 0.2772815),
    3: (1.205, 5.849, 0.2413087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0035135, -0.00016331, 3.6714e-06, -3.0627e-08),
    2: (0.0, 0.0014769, 0.00028048, -3.9132e-05, 1.2947e-06),
    3: (0.0, -0.0015278, 5.5644e-05, -5.8102e-06, -2.9753e-07),
    5: (0.0, -0.00039872, 0.0046257, -0.0030957, 0.00022852),
    7: (0.0, -0.005177, -0.0022711, 0.00035648, -2.4612e-05),
    8: (0.0, 0.0024581, -0.0054894, 0.00084949, -4.8582e-05),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-20.946, 1.027, 1.522),  # 1
        (4.831, d2, None),
        (4.255, 6.0, 1.77188),
        (-4.003, 1.0, 1.84506),
        (-23.215, 0.2, None),  # 5
        (0.0, d6, None),
        (4.579, 1.029, 1.522),
        (6.909, 0.249, None),
        (0.0, 2.2, 1.5168),
        (0.0, d10, None),  # 10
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
