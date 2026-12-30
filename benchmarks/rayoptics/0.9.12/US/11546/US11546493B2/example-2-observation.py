"""Viewfinder of the reversed Galilean type, angular magnification 0.511. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.4537, 0.4146),
    2: (1.4254, 1.4429),
    3: (0.3971, 2.4712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.0008376564, -8.8730427e-06, 5.7447627e-08, -2.4177783e-10),
    11: (0.0, 0.00082798383, -7.3546377e-06, 4.0704856e-08, -1.720896e-10),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-91.4232, 2.1289, 1.9007),  # 1
        (19.2288, 1.8416, None),
        (0.0, 7.592, 1.70155),
        (0.0, 7.592, 1.70155),
        (0.0, 0.273, None),  # 5
        (-252.4175, 0.6561, 1.9007),
        (30.5503, d7, None),
        (22.2186, 3.9568, 1.9007),
        (-30.9248, d9, None),
        (-15.4336, 0.6365, 1.63351),  # 10
        (-20.6954, 0.1071, None),
        (0.0, 1.0, 1.5168),
        (0.0, 17.5, None),
        (0.0, 0.0, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre_1"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["dioptre_2"] = 1000 / focus(lens)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["dioptre_3"] = 1000 / focus(lens)
print(json.dumps(out))
