"""Zoom lens, 8 elements, 5.42 to 10.3 mm, f/2.9 to 3.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d12, d16, d18
    1: (9.0323, 4.1301, 1.1918, 1.301343),
    2: (4.7083, 8.4333, 1.0422, 1.301905),
    3: (1.9438, 10.4009, 2.1946, 1.302172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.9887, 0.0020003, -4.1864e-05, 1.111e-06, -1.7325e-08, 0.0),
    6: (-0.36931, -0.000287, 3.5994e-05, -2.7362e-07, 7.0024e-07, -6.134e-08),
    16: (-9.6168, 8.0582e-05, -7.8746e-07, 1.197e-07, -6.9046e-09, -7.3177e-08),
}  # fmt: skip


def rows(d4, d12, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (130.04, 1.0, 1.816),  # 1
        (4.234, 1.6, None),
        (8.024, 1.9, 1.847),
        (29.05, d4, None),
        (0.0, 0.5, None),  # 5
        (5.949, 1.7, 1.806),
        (164.163, 0.2, None),
        (8.546, 1.1, 1.773),
        (-32.176, 0.55, 1.847),
        (4.086, 0.95, None),  # 10
        (-32.17, 1.0, 1.816),
        (-11.095, d12, None),
        (27.406, 1.4, 1.729),
        (-16.346, 0.5, None),
        (-21.806, 1.0, 1.497),  # 15
        (-21.809, d16, None),
        (0.0, 2.7, 1.516),
        (0.0, d18, None),  # 18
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
out["f_group3"] = focal_length(build(table[12:16], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
