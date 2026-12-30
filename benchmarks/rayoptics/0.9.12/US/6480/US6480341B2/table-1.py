"""Zoom lens, 8 elements, 25.2 to 66.5 mm, f/4.1 to 7.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12, d16
    1: (2.8376, 2.4413, 9.2832, 7.634745),
    2: (6.1764, 1.9145, 4.6885, 19.969602),
    3: (10.1443, 1.1651, 2.9393, 28.854082),
    4: (14.9116, 0.4196, 1.4707, 39.711269),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.9263e-05, 1.1903e-06, -7.565e-08, 1.3919e-09),
    12: (2.346, 0.00017152, 4.5571e-07, 1.952e-08, -1.8749e-10),
    13: (-3.7617, 7.0681e-05, -1.2571e-06, 2.2397e-08, -1.0092e-10),
}  # fmt: skip


def rows(d4, d8, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-73.9297, 0.9, 1.8061),  # 1
        (4127.6121, 0.1, None),
        (32.3347, 2.3496, 1.58913),
        (-207.2232, d4, None),
        (-20.1825, 0.8, 1.8042),  # 5
        (23.5388, 0.1, None),
        (14.3409, 1.339, 1.80518),
        (24.8834, d8, None),
        (0.0, 0.85, None),
        (15.1345, 1.5, 1.92286),  # 10
        (9.2552, 3.3849, 1.7433),
        (-17.6535, d12, None),
        (-32.8888, 3.5, 1.68893),
        (-15.3882, 2.6668, None),
        (-9.7543, 1.0, 1.7725),  # 15
        (-139.0915, d16, None),  # 16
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
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:8], first=5))
out["f_g3"] = focal_length(build(table[9:12], first=10))
out["f_g4"] = focal_length(build(table[12:16], first=13))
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
print(json.dumps(out))
