"""Zoom viewfinder, angular magnification 0.44 to 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9
    1: (23.7681, 1.0),
    2: (9.713, 9.319),
    3: (1.3346, 23.4332),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.34, 9.5397e-06, 3.5718e-08, -2.2217e-09, -6.384e-11),
    9: (-0.5, -5.4144e-07, 1.7239e-07, 1.92e-09, -1.5859e-10),
    15: (-1.15, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (88.7854, 1.5, 1.53636),  # 1
        (7.2794, 3.5, None),
        (10.0306, 2.7, 1.72825),
        (12.8643, d4, None),
        (19.354, 4.2, 1.62374),  # 5
        (-10.5901, 1.0, 1.80518),
        (-27.4573, 2.5, None),
        (-7.8003, 2.8, 1.49108),
        (-7.1325, d9, None),
        (0.0, 1.0, 1.52216),  # 10
        (0.0, 27.1647, None),
        (0.0, 1.0, None),
        (0.0, 3.8, 1.49108),
        (-16.1, 26.0, None),
        (28.83, 3.2, 1.49108),  # 15
        (-500.0, 2.4, None),
        (40.0, 2.2, 1.49108),
        (-500.0, 15.0, None),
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
