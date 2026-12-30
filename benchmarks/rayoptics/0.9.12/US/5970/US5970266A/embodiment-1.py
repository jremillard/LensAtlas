"""Viewfinder, 6 elements, angular magnification 0.3 to 0.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.54, 4.13, 0.6),
    2: (3.68, 3.66, 4.9),
    3: (1.26, 1.74, 10.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000672145, 2.3628e-05, -2.32149e-06, 5.83859e-08),
    3: (0.0, -0.000520754, -5.86045e-05, 7.33729e-06, -4.78579e-07),
    5: (0.0, -0.00357807, -3.27918e-05, -1.51508e-05, 1.85175e-06),
    6: (0.0, -0.000945186, 1.64627e-05, -3.33427e-06, 4.42304e-07),
    11: (0.0, -0.00011936, 1.9029e-06, -6.8942e-08, 6.7482e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-10.413, 1.0, 1.58423),  # 1
        (9.679, d2, None),
        (5.499, 1.8, 1.49241),
        (71.492, d4, None),
        (-14.955, 2.89, 1.49241),  # 5
        (-5.285, d6, None),
        (0.0, 14.65, 1.52542),
        (0.0, 1.0, None),
        (9.102, 29.5, 1.52542),
        (0.0, 1.55, None),  # 10
        (12.554, 2.1, 1.49241),
        (-61.222, 16.5, None),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
