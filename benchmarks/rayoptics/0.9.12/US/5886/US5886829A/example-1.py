"""Zoom lens, 5 elements, 30.9 to 72.82 mm, f/4.9 to 7.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.219, 7.494, 8.7),
    2: (4.221, 5.502, 13.74),
    3: (5.94, 3.773, 19.9),
    4: (7.432, 2.281, 27.44),
    5: (8.713, 1.0, 36.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    8: (-1.0739, 5.516e-05, 9.344e-06, -6.921e-07, 2.442e-08, -4.209e-10, 2.769e-12, 0.0, 0.0),
    9: (-0.2371, 0.0001618, 3.103e-06, -2.277e-07, 7.998e-09, -1.411e-10, 6.14e-13, 1.293e-14, -1.274e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (10.9567, 3.26, 1.609),  # 1
        (-56.759, 1.0, 1.769),
        (19.8575, 4.0, None),
        (0.0, d4, None),
        (-7.7185, 1.0, 1.498),  # 5
        (-12.6465, 0.25, None),
        (25.9235, 4.474, 1.502),
        (-10.179, d8, None),
        (-10.213, 1.7, 1.586),
        (207.317, d10, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:3], first=1))
out["fg2"] = focal_length(build(table[4:8], first=5))
out["fg3"] = focal_length(build(table[8:10], first=9))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
