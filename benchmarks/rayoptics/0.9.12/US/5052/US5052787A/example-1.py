"""Viewfinder, 5 elements, angular magnification 0.487 to 0.896. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (0.676, 13.513),
    2: (7.632, 2.464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.1779, -2.90187e-06, 1.11976e-08, 5.17127e-10, -2.78881e-12),
    2: (-112.403, -3.69808e-05, 3.69766e-07, -1.17404e-09, 7.51071e-13),
    3: (-96.5595, -0.000176477, 3.54923e-06, -2.39254e-08, 5.65043e-11),
    4: (-0.477, 0.000302017, -7.44094e-06, 1.70802e-07, 5.98925e-10),
    5: (76.1502, 4.66821e-05, 6.65103e-06, -9.15617e-08, 2.25245e-09),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (24.256, 5.157, 1.49186),  # 1
        (-42.915, d2, None),
        (-22.352, 1.4, 1.49186),
        (10.308, d4, None),
        (-53.776, 1.0, 1.49186),  # 5
        (33.029, 9.235, None),
        (0.0, 0.5, 1.49186),
        (0.0, 0.5, None),
        (35.034, 1.518, 1.49186),
        (-29.432, 11.0, None),  # 10
        (0.0, 0.0, None),  # 11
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
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
print(json.dumps(out))
