"""Zoom lens, 7 elements, 8.25 to 23.35 mm, f/2.88 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (17.441, 7.377, 2.23, 1.979242),
    2: (7.55, 13.255, 2.504, 1.972212),
    3: (1.9, 23.8, 2.475, 1.946714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.01053, 0.00070921, -8.2927e-06, 1.1566e-07, -7.9377e-10),
    6: (-1.79802, 0.00025005, -1.0578e-06, 1.9996e-08, -9.496e-10),
    14: (0.0, 0.00011572, -5.3451e-06, 1.7214e-07, -2.204e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (124.787, 1.0, 1.816),  # 1
        (7.462, 2.41, None),
        (12.249, 1.76, 1.847),
        (27.84, d4, None),
        (0.0, 0.5, None),  # 5
        (8.059, 1.8, 1.806),
        (1609.948, 0.2, None),
        (15.173, 1.49, 1.773),
        (-42.814, 1.29, 1.805),
        (5.607, 1.38, None),  # 10
        (44.681, 1.17, 1.729),
        (-44.701, d12, None),
        (32.271, 1.8, 1.697),
        (-38.5, d14, None),
        (0.0, 2.97, 1.516),  # 15
        (0.0, d16, None),  # 16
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = focal_length(build(table[0:4], first=1))
out["f_group2"] = focal_length(build(table[5:12], first=6))
out["f_group3"] = focal_length(build(table[12:14], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
