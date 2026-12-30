"""Zoom lens, 10 elements, 1 to 7.79 mm, f/1.86 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d22
    1: (0.16, 2.24, 0.68, 0.39, 0.249582),
    2: (1.41, 0.99, 0.32, 0.74, 0.261663),
    3: (2.14, 0.26, 0.68, 0.38, 0.269687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.299301, -0.0252283, -0.00896295, -0.00354838, 0.00315122),
    17: (-0.281863, -0.0156598, 0.0322462, 0.0644363, -0.0541075),
    18: (-5.37213, -0.037426, 0.0230585, -0.00267079, -0.144925),
}  # fmt: skip


def rows(d5, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.7772, 0.1739, 1.84666),  # 1
        (3.1453, 0.7609, 1.60311),
        (-36.7529, 0.0326, None),
        (2.7433, 0.4891, 1.7725),
        (8.3269, d5, None),  # 5
        (6.5847, 0.1087, 1.7725),
        (0.9898, 0.3478, None),
        (-1.8354, 0.1087, 1.6968),
        (1.4686, 0.2174, None),
        (1.9545, 0.2391, 1.84666),  # 10
        (7.0798, d11, None),
        (0.0, 0.24, None),
        (1.52137, 0.6304, 1.58313),
        (-14.1577, d14, None),
        (1.987, 0.1087, 1.84666),  # 15
        (0.9927, 0.0283, None),
        (1.04193, 0.7609, 1.58313),
        (-2.52232, d18, None),
        (-2.8966, 0.1304, 1.834),
        (-29.9496, 0.5, None),  # 20
        (0.0, 0.8696, 1.51633),
        (0.0, d22, None),  # 22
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
