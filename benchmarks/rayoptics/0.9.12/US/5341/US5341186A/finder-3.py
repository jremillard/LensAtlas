"""Zoom viewfinder, angular magnification 0.35 to 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.315, 9.035),
    2: (3.316, 7.76),
    3: (4.876, 6.199),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 8.8004e-05, -1.1053e-06, 1.0553e-08),
    3: (0.0, 0.0012665, -4.5753e-05, 1.0995e-06),
    5: (0.0, -0.0010343, 3.2423e-05, -1.4015e-06),
    6: (0.0, 0.0011272, -3.7745e-06, 1.4733e-06),
    9: (0.0, -0.00013389, 5.2248e-06, -1.2695e-07),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (11.985, 2.925, 1.49241),  # 1
        (-50.324, d2, None),
        (-9.721, 1.0, 1.58423),
        (7.328, d4, None),
        (5.813, 10.5, 1.49241),  # 5
        (-7.078, 8.268, None),
        (14.144, 30.0, 1.49241),
        (0.0, 0.7, None),
        (15.09, 4.0, 1.49241),
        (-34.368, 15.0, None),  # 10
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
