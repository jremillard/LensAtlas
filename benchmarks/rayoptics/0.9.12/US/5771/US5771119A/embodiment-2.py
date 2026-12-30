"""Zoom viewfinder, angular magnification 0.32 to 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.8, 18.417, 4.75),
    2: (6.524, 11.299, 7.149),
    3: (5.724, 4.087, 15.221),
}

ASPHERES = {  # surface: K, A4, A6
    2: (1.18718634036, 0.0001771692856939, 0.0),
    4: (-5.376611095, 0.0, 0.0),
    5: (-8.348755689, 0.0001214176906207, -2.638566830767e-06),
    12: (-11.19761956, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.5, 1.49176),  # 1
        (-16.129, d2, None),
        (-12.285, 1.0, 1.49176),
        (8.714, d4, None),
        (12.439, 3.03, 1.49176),  # 5
        (-11.753, d6, None),
        (0.0, 11.0, None),
        (11.1, 4.5, 1.49176),
        (0.0, 4.8, None),
        (0.0, 25.4, 1.49176),  # 10
        (0.0, 2.55, None),
        (26.842, 3.0, 1.49176),
        (-22.671, 17.0, None),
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
