"""Zoom viewfinder, angular magnification 0.36 to 0.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (4.833, 10.047, 8.93),
    2: (1.833, 7.203, 14.775),
    3: (1.2, 1.908, 20.703),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.002043, 2.1201e-05, -1.2153e-07),
    3: (0.0, -0.0025267, 7.1625e-07, -1.6661e-08),
    5: (0.0, -0.00018141, 3.2813e-05, -2.744e-06),
    11: (0.0, -3.5281e-05, -8.9458e-08, -1.5212e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-17.7499, 1.0, 1.58362),  # 1
        (8.3198, d2, None),
        (5.6779, 1.5411, 1.4923),
        (15.031, d4, None),
        (15.0642, 1.6516, 1.4923),  # 5
        (-13.6408, d6, None),
        (10.8787, 9.2888, 1.4923),
        (0.0, 1.0, None),
        (0.0, 31.7178, 1.4923),
        (-17.4854, 1.0, None),  # 10
        (12.1548, 4.9248, 1.4923),
        (18.5321, 15.0, None),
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
