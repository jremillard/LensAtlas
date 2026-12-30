"""Zoom viewfinder, angular magnification 0.45 to 1.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (12.296, 1.782, 1.957),
    2: (5.823, 4.643, 5.569),
    3: (1.851, 2.961, 11.223),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0001448, -8.142e-06, 5.918e-07),
    3: (0.0, -0.00077814, -5.5677e-06, -5.3661e-07),
    7: (0.0, -0.00029784, 2.074e-06, -2.1629e-07),
    13: (0.0, -7.1782e-05, -1.463e-06, 3.1012e-08),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-13.136, 1.0, 1.58362),  # 1
        (13.736, d2, None),
        (5.61, 4.175, 1.4923),
        (-43.859, 1.022, None),
        (9.818, 1.293, 1.58362),  # 5
        (4.925, d6, None),
        (6.933, 1.797, 1.4923),
        (-75.432, d8, None),
        (-10.84, 11.412, 1.4923),
        (-79.78, 1.92, None),  # 10
        (10.459, 29.781, 1.4923),
        (0.0, 0.7, None),
        (12.684, 2.078, 1.4923),
        (-54.879, 15.0, None),
        (0.0, 0.0, None),  # 15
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
