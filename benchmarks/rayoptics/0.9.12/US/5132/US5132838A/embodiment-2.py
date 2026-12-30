"""Zoom viewfinder, angular magnification 0.45 to 0.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (9.3593, 0.4407),
    2: (4.8994, 3.7246),
    3: (1.6154, 8.1846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.29, 0.00015261, 3.4705e-06, 4.3596e-08, -8.9915e-09),
    8: (-0.54, 3.2964e-05, 4.7455e-07, -5.2798e-08, -5.6198e-09),
    14: (-2.4, 0.0, 0.0, -5e-10, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (23.897, 1.1, 1.53636),  # 1
        (4.475, 2.8, None),
        (5.6358, 1.7, 1.49108),
        (7.1059, d4, None),
        (10.977, 2.4, 1.49108),  # 5
        (-15.13, 1.5, None),
        (-5.0303, 1.8, 1.49108),
        (-4.742, d8, None),
        (0.0, 0.7, 1.52216),
        (0.0, 18.5, None),  # 10
        (0.0, 0.2, None),
        (0.0, 2.9, 1.49108),
        (-12.102, 20.99, None),
        (20.064, 4.8, 1.49108),
        (-29.51, 16.0, None),  # 15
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
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
