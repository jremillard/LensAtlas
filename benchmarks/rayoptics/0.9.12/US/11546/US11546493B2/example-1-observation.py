"""Viewfinder of the reversed Galilean type, angular magnification 0.516. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11
    1: (2.758, 0.402),
    2: (1.6, 1.56),
    3: (0.442, 2.718),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    12: (0.0, -0.00048949584, -1.5767401e-05, 8.7483941e-07, -1.9593181e-08, 1.9633465e-10, -1.2145846e-12, 4.0950783e-14, -8.2205764e-16, 4.9128065e-18),
    13: (0.0, -0.00050189826, -2.53965e-05, 1.413682e-06, -2.7436206e-08, -2.0846641e-10, 1.922081e-11, -3.3544294e-13, 2.3195722e-15, -4.7719756e-18),
}  # fmt: skip


def rows(d9, d11):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0, 1.9007),  # 1
        (22.5571, 1.97, None),
        (-44.2603, 0.7, 1.883),
        (88.0655, 0.4, None),
        (0.0, 7.5, 1.79952),  # 5
        (0.0, 7.5, 1.79952),
        (0.0, 0.15, None),
        (67.3216, 0.58, 1.98613),
        (29.218, d9, None),
        (25.7876, 3.66, 1.95375),  # 10
        (-33.3649, d11, None),
        (14.3772, 1.0, 1.53389),
        (10.493, 1.3, None),
        (0.0, 1.0, 1.491),
        (0.0, 15.0, None),  # 15
        (0.0, 0.0, None),  # 16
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
