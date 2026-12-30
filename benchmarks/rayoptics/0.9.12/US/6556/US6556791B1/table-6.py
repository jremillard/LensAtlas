"""Zoom viewfinder that shares its front lenses with an electronic camera, 0.32x to 0.71x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (14.284, 0.3),
    2: (11.65, 1.264),
    3: (10.218, 2.043),
    4: (8.01, 3.684),
    5: (6.563, 5.229),
    6: (5.385, 7.002),
}

ASPHERES = {  # surface: K, A4
    7: (0.0, -0.00185786),
    10: (0.0, -0.00128563),
    13: (0.0, 0.000200858),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.4791, 0.75, 1.88815),  # 1
        (6.6466, d2, None),
        (13.2967, 1.833, 1.83945),
        (-19.1063, d4, None),
        (0.0, 3.24, None),  # 5
        (0.0, 5.942, None),
        (-6.21371, 3.909, 1.5956),
        (-214.2158, 2.958, None),
        (23.5217, 3.714, 1.52692),
        (-14.87332, 0.75, None),  # 10
        (0.0, 6.882, None),
        (10.6618, 5.579, 1.52692),
        (-20.69256, 2.004, None),
        (-12.5, 5.772, 1.52692),
        (0.0, 7.5, 1.52692),  # 15
        (0.0, 8.253, 1.52692),
        (0.0, 12.886, 1.52692),
        (-9.3851, 1.031, None),
        (-7.7269, 1.5, 1.5956),
        (40.16704, 0.75, None),  # 20
        (25.43669, 2.666, 1.52692),
        (-14.77141, 13.92, None),
        (0.0, 0.0, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["gamma_4"] = angular_magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["gamma_5"] = angular_magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["gamma_6"] = angular_magnification(lens)
out["pupil_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
