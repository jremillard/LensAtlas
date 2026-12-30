"""Viewfinder, 5 elements, angular magnification 0.4 to 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (10.324, 1.674, 15.065),
    2: (3.923, 4.819, 18.32),
    3: (0.856, 4.336, 21.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00080018, -7.0979e-07, -1.8476e-06),
    5: (0.0, -0.00033777, 8.2249e-06, -5.9676e-07),
    9: (0.0, -3.2497e-05, 5.3472e-07, -8.6017e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-17.182, 1.56, 1.58362),  # 1
        (19.9285, d2, None),
        (4.7767, 3.276, 1.49216),
        (5.0369, d4, None),
        (10.502, 2.6, 1.49216),  # 5
        (-12.5581, d6, None),
        (11.4942, 33.6465, 1.49216),
        (0.0, 2.1, None),
        (23.4957, 2.8, 1.49216),
        (-26.75, 16.3, None),  # 10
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
