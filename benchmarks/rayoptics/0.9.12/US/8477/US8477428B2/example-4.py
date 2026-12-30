"""Zoom lens, 20 elements, 3.4 to 19.95 mm, f/1.65 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d12, d20, d29, d39
    1: (6.23, 0.69, 28.73, 4.32, 4.2),
    2: (10.75, 12.57, 11.17, 2.41, 7.27),
    3: (11.33, 20.83, 2.69, 2.95, 6.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (-0.626476, -1.35973e-05, -3.81927e-09, -1.15496e-10),
}  # fmt: skip


def rows(d5, d12, d20, d29, d39):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (42.429, 2.5, 1.883),  # 1
        (22.513, 8.49, None),
        (382.913, 2.0, 1.84666),
        (-179.884, 1.5, 1.90366),
        (40.101, d5, None),  # 5
        (40.878, 6.62, 1.60342),
        (-55.4, 0.2, None),
        (41.431, 1.5, 1.84666),
        (18.625, 5.58, 1.48749),
        (387.123, 0.2, None),  # 10
        (33.478, 3.08, 1.744),
        (-240.224, d12, None),
        (687.031, 1.0, 1.883),
        (9.777, 2.25, None),
        (68.652, 0.8, 1.7725),  # 15
        (19.413, 1.35, None),
        (-70.965, 0.8, 1.713),
        (44.502, 0.65, None),
        (18.575, 1.75, 1.92286),
        (97.695, d20, None),  # 20
        (0.0, 2.38, None),
        (21.325, 1.68, 1.92286),
        (-387.249, 0.7, None),
        (-29.767, 0.9, 2.0033),
        (21.954, 5.0, None),  # 25
        (20.801, 3.65, 1.68893),
        (-28.138, 2.94, None),
        (-238.258, 0.9, 1.834),
        (23.346, d29, None),
        (19.45, 4.01, 1.48749),  # 30
        (-25.408, 0.49, None),
        (33.338, 1.85, 1.60311),
        (-96.142, 0.68, None),
        (-27.65, 0.8, 2.00069),
        (21.446, 0.7, None),  # 35
        (48.563, 2.45, 1.60311),
        (-26.652, 0.49, None),
        (21.395, 2.65, 1.6968),
        (-87.853, d39, None),
        (0.0, 20.0, 1.58913),  # 40
        (0.0, 3.85, 1.51633),
        (0.0, 1.0, None),  # 42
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
print(json.dumps(out))
