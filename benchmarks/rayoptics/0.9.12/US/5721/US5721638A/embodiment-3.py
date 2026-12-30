"""Zoom viewfinder, angular magnification 0.32 to 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (3.493, 9.698, 1.0),
    2: (4.028, 2.144, 8.012),
    3: (1.775, 0.973, 11.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.252602, -0.0002814715, -5.939593e-05, 0.0, 0.0),
    3: (-75.32519, -0.002055144, -0.000239654, 1.182074e-05, -2.041804e-07),
    4: (-110.5365, 0.001990969, -0.0005777878, 4.361359e-05, -1.182438e-06),
    5: (-49.41326, 0.001682265, -0.0001810961, 9.707358e-06, -2.196872e-07),
    12: (-989.9499, 0.005217551, -0.0004040185, 1.783187e-05, -3.293973e-07),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.151, 1.1, 1.492),  # 1
        (8.377, d2, None),
        (-28.228, 1.3, 1.492),
        (13.656, d4, None),
        (13.062, 1.77, 1.73077),  # 5
        (-10.883, 0.1, None),
        (-12.446, 0.85, 1.84666),
        (27.906, 2.39, 1.48749),
        (-7.043, d9, None),
        (0.0, 14.3, 1.5168),  # 10
        (0.0, 0.7, None),
        (8.096, 2.0, 1.492),
        (26.621, 3.06, None),
        (0.0, 23.9, 1.5168),
        (0.0, 1.85, None),  # 15
        (26.415, 3.3, 1.67003),
        (-7.062, 0.83, 1.74077),
        (-20.939, 15.84, None),
        (0.0, 0.0, None),  # 19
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
