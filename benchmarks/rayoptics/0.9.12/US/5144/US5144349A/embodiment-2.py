"""Viewfinder, 6 elements, angular magnification 0.45 to 0.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (5.666, 2.929, 1.0),
    2: (3.187, 3.555, 2.853),
    3: (1.0, 2.678, 5.917),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00054981, 6.1371e-05, -8.3405e-07),
    3: (0.0, -0.0035455, -0.00010891, -4.271e-05),
    5: (0.0, -0.0011841, 7.5238e-07, -5.441e-07),
    11: (0.0, -0.00010537, 1.3226e-06, -1.7672e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-17.8836, 1.0, 1.58362),  # 1
        (12.6197, d2, None),
        (2.9302, 2.8486, 1.4923),
        (3.0113, d4, None),
        (5.5548, 2.2399, 1.4923),  # 5
        (-36.5869, d6, None),
        (0.0, 11.5, 1.4923),
        (0.0, 2.0, None),
        (10.159, 30.0, 1.4923),
        (0.0, 0.7, None),  # 10
        (11.6901, 2.6163, 1.4923),
        (-91.2652, 15.0, None),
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
