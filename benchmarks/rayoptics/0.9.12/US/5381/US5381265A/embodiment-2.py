"""Zoom viewfinder, angular magnification 0.42 to 0.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (6.3925, 10.6011),
    2: (3.34, 13.0065),
    3: (0.8696, 16.0853),
}

ASPHERES = {  # surface: K, A8, A10
    3: (-10.515, 9.9973e-07, -7.7249e-08),
    5: (-11.878, 3.1355e-09, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-15.6777, 1.2, 1.5741),  # 1
        (33.8468, d2, None),
        (13.6162, 3.6, 1.49108),
        (-9.3462, d4, None),
        (16.2139, 3.6, 1.49108),  # 5
        (-15.9508, 4.3915, None),
        (0.0, 0.7, 1.52216),
        (0.0, 4.5, None),
        (0.0, 26.0, 1.49108),
        (-25.4, 1.0, None),  # 10
        (23.8, 2.4, 1.49108),
        (-147.8, 15.0, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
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
