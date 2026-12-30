"""Zoom viewfinder, angular magnification 0.39 to 0.719. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.167, 1.387),
    2: (8.786, 5.348),
    3: (4.826, 10.729),
}

ASPHERES = {  # surface: K, A4, A6
    1: (137.0039, 9.793942e-07, 0.0),
    9: (-0.724112, 7.45083e-07, -1.623024e-07),
    12: (-1.12, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (166.937, 1.7, 1.585),  # 1
        (16.254, 4.65, None),
        (-35.488, 1.7, 1.491),
        (38.052, d4, None),
        (197.339, 3.95, 1.713),  # 5
        (-26.916, 0.12, None),
        (19.955, 5.35, 1.713),
        (-378.114, d8, None),
        (-42.573, 1.3, 1.491),
        (12.621, 1.6, None),  # 10
        (-34.882, 1.3, 1.491),
        (37.44, 11.8, None),
        (0.0, 1.8, 1.491),
        (-24.126, 12.0, None),
        (0.0, 0.0, None),  # 15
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
