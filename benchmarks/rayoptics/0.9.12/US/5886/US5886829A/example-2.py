"""Zoom lens, 5 elements, 29.04 to 96.2 mm, f/6 to 8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (2.5, 11.606, 6.11),
    2: (7.103, 7.009, 16.24),
    3: (9.752, 4.359, 26.46),
    4: (11.1, 3.011, 34.12),
    5: (13.172, 0.94, 52.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.67534, -4.5602e-05, 2.0976e-07, -4.313e-08, 1.2576e-09, -1.8555e-11, 9.3205e-14, 0.0, 0.0),
    8: (-1.10399, 2.1189e-05, 1.6043e-07, -5.6774e-08, 4.8519e-09, -1.5973e-10, 1.7762e-12, 0.0, 0.0),
    9: (-0.91835, 5.843e-05, 6.0454e-07, -1.9442e-08, 3.9056e-10, -7.3772e-12, 5.7137e-14, 3.9965e-17, -1.5986e-18),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (12.547, 2.892, 1.617),  # 1
        (-80.623, 1.0, 1.809),
        (23.418, d3, None),
        (0.0, 4.0, None),
        (-7.556, 1.2, 1.498),  # 5
        (-11.068, 0.2, None),
        (48.316, 4.226, 1.514),
        (-10.944, d8, None),
        (-11.383, 1.2, 1.514),
        (78.389, d10, None),  # 10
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
