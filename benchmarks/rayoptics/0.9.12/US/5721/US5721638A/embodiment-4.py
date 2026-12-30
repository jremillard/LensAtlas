"""Zoom viewfinder, angular magnification 0.3 to 0.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (3.242, 10.112, 1.0),
    2: (4.465, 2.44, 7.447),
    3: (2.5, 0.972, 10.898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.307603, -0.0001940226, -4.862763e-05, 0.0, 0.0),
    3: (-110.0, -0.00191646, -9.219066e-06, -2.553352e-05, 1.840787e-06),
    4: (-42.95365, 0.003469372, -0.0006871324, 4.514409e-05, -1.027063e-06),
    5: (-39.56304, 0.001503123, -0.0001595635, 7.511646e-06, -1.436564e-07),
    12: (-100.0, 0.002863686, -0.0001916809, 6.066814e-06, -6.78115e-08),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (21.04, 1.1, 1.492),  # 1
        (11.111, d2, None),
        (-100.0, 1.3, 1.492),
        (8.891, d4, None),
        (12.384, 1.71, 1.73077),  # 5
        (-10.32, 0.08, None),
        (-9.288, 0.85, 1.84666),
        (76.422, 2.31, 1.48749),
        (-6.318, d9, None),
        (0.0, 14.3, 1.5168),  # 10
        (0.0, 0.7, None),
        (9.953, 2.0, 1.492),
        (49.911, 4.06, None),
        (0.0, 25.3, 1.5168),
        (0.0, 1.9, None),  # 15
        (29.168, 3.64, 1.67003),
        (-7.798, 0.92, 1.74077),
        (-23.121, 17.49, None),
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
