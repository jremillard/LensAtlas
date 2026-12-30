"""Zoom viewfinder, angular magnification 0.38 to 0.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.6017, 19.1186),
    2: (6.178, 24.5082),
    3: (0.8823, 32.8375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.24, -1.7697e-05, 4.5178e-06, -1.859e-07, 1.5569e-10),
    8: (-0.56, -2.0298e-05, -3.7076e-06, -3.0807e-08, 7.8467e-10),
    14: (-2.35, 0.0, 0.0, -3e-10, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (79.9325, 1.3, 1.5644),  # 1
        (5.5345, 2.1, None),
        (6.9037, 2.3, 1.49108),
        (11.351, d4, None),
        (12.6894, 2.6, 1.49108),  # 5
        (-19.0105, 1.6, None),
        (-5.2294, 2.4, 1.49108),
        (-5.0604, d8, None),
        (23.0, 3.2, 1.49108),
        (-23.0, 0.6, None),  # 10
        (0.0, 0.2, None),
        (0.0, 36.75, 1.56882),
        (0.0, 0.5, None),
        (20.988, 3.2, 1.49108),
        (-30.012, 15.0, None),  # 15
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
