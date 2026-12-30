"""Zoom viewfinder, angular magnification 0.42 to 0.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.368, 5.086, 1.0),
    2: (5.327, 2.576, 6.541),
    3: (1.0, 1.0, 12.451),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.9314e-05, -6.5992e-05, 1.007e-05),
    4: (0.0, 0.00086082, 9.3316e-06, 2.1507e-07),
    6: (0.0, -0.00017827, -4.1289e-06, 3.2563e-07),
    12: (0.0, 5.9684e-05, -1.6497e-06, 3.6267e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-24.5704, 1.0, 1.58362),  # 1
        (287.6149, d2, None),
        (7.6144, 6.7546, 1.4926),
        (-8.5293, d4, None),
        (-10.386, 1.0, 1.58362),  # 5
        (294.3148, d6, None),
        (11.5522, 2.8, 1.4926),
        (0.0, 1.0, None),
        (31.633, 34.64, 1.4926),
        (0.0, 0.41, None),  # 10
        (19.0038, 2.5, 1.4926),
        (-31.8279, 13.5, None),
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
