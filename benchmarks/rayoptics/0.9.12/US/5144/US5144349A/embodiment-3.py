"""Viewfinder, 7 elements, angular magnification 0.44 to 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (15.928, 2.018, 12.221),
    2: (6.986, 6.32, 16.861),
    3: (1.229, 1.855, 27.083),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00015328, 1.0667e-05, -2.2246e-07),
    3: (0.0, -0.00041896, 6.0583e-06, -1.6789e-07),
    7: (0.0, 2.0847e-05, -7.7204e-06, 2.2006e-07),
    13: (0.0, -5.1692e-05, 5.3472e-07, -8.6017e-09),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-50.4139, 1.56, 1.58362),  # 1
        (18.0604, d2, None),
        (8.469, 4.022, 1.4923),
        (-17.1715, 0.3873, None),
        (21.1772, 1.0, 1.58362),  # 5
        (8.2486, d6, None),
        (12.8699, 1.6024, 1.4923),
        (28.2815, d8, None),
        (11.9246, 3.0, 1.4923),
        (0.0, 2.5, None),  # 10
        (0.0, 33.7221, 1.4923),
        (0.0, 2.1, None),
        (16.581, 2.8, 1.4923),
        (-48.918, 16.3, None),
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
