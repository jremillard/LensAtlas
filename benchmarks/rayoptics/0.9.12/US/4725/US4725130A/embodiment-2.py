"""Zoom viewfinder, angular magnification 0.406 to 0.749. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (20.204, 1.41),
    2: (14.464, 5.634),
    3: (10.24, 11.374),
}

ASPHERES = {  # surface: K, A4
    2: (-0.196027, -2.219476e-05),
    4: (-0.624045, -6.02606e-06),
    5: (-7.229509, -3.151942e-06),
    8: (-56.14343, 2.31673e-06),
    9: (-2.612429, 9.197489e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-191.722, 1.7, 1.491),  # 1
        (10.81, 2.6, None),
        (-49.842, 1.7, 1.491),
        (29.785, d4, None),
        (53.052, 3.75, 1.491),  # 5
        (-21.082, 0.15, None),
        (16.872, 3.95, 1.491),
        (-180.215, d8, None),
        (-31.998, 1.5, 1.491),
        (16.787, 12.0, None),  # 10
        (0.0, 0.0, None),  # 11
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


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
out["f2"] = focal_length(build(table[4:8], first=5))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
