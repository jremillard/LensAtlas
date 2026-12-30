"""Zoom viewfinder, angular magnification 0.36 to 0.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.34, 13.84, 0.5),
    2: (4.157, 10.746, 7.784),
    3: (4.127, 3.53, 15.029),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00059278, -1.6171e-05, 6.952e-07),
    3: (0.0, -0.00079977, 6.4308e-06, -2.3514e-06),
    5: (0.0, -5.0483e-05, -2.3564e-06, 1.0484e-07),
    7: (0.0, -0.00010553, 3.989e-06, -8.5819e-08),
    11: (0.0, -6.6373e-05, 1.4072e-07, -5.9412e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (54.6124, 1.0, 1.58362),  # 1
        (7.3448, d2, None),
        (4.2291, 1.5, 1.4923),
        (4.9451, d4, None),
        (22.357, 2.8131, 1.4923),  # 5
        (-15.9292, d6, None),
        (13.8872, 20.5, 1.4923),
        (0.0, 1.0, None),
        (0.0, 25.0, 1.4923),
        (0.0, 1.3916, None),  # 10
        (19.0006, 4.8975, 1.4923),
        (-20.7486, 18.9969, None),
        (0.0, 0.0, None),  # 13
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
