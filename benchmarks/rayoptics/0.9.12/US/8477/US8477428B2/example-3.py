"""Zoom lens, 21 elements, 2.07 to 14.01 mm, f/1.65 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.1  # no value depends on it

POSITIONS = {  # d8, d15, d23, d24, d32, d42
    1: (12.31, 0.68, 24.42, 13.22, 6.32, 4.21),
    2: (14.33, 19.89, 8.75, 7.67, 2.96, 7.57),
    3: (14.54, 31.1, 2.75, 2.25, 4.1, 6.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    29: (-0.863394, -1.31276e-05, -5.20647e-08, -1.27987e-10),
}  # fmt: skip


def rows(d8, d15, d23, d24, d32, d42):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (61.557, 3.0, 1.90366),  # 1
        (31.5, 15.01, None),
        (71.031, 7.01, 1.92286),
        (1201.205, 0.98, None),
        (38.44, 1.99, 1.90366),  # 5
        (16.472, 7.34, None),
        (50.571, 1.5, 1.90366),
        (19.622, d8, None),
        (75.307, 7.0, 1.60311),
        (-23.818, 0.2, None),  # 10
        (-47.95, 1.5, 1.90366),
        (26.505, 5.89, 1.60342),
        (-40.872, 0.2, None),
        (41.125, 3.49, 1.6968),
        (-68.846, d15, None),  # 15
        (150.004, 1.0, 1.883),
        (9.797, 1.95, None),
        (82.49, 0.8, 1.883),
        (34.594, 0.92, None),
        (-46.375, 0.8, 1.83481),  # 20
        (164.82, 0.29, None),
        (19.296, 1.63, 1.92286),
        (137.191, d23, None),
        (0.0, d24, None),
        (21.756, 2.37, 1.92286),  # 25
        (-43.338, 0.69, None),
        (-22.383, 0.9, 2.0033),
        (23.211, 5.0, None),
        (18.96, 4.05, 1.68893),
        (-21.913, 0.7, None),  # 30
        (-82.299, 0.9, 2.0033),
        (22.531, d32, None),
        (18.995, 4.01, 1.497),
        (-28.286, 0.49, None),
        (44.698, 1.94, 1.62299),  # 35
        (-60.407, 0.68, None),
        (-27.523, 0.8, 2.00069),
        (21.328, 0.99, None),
        (73.814, 2.31, 1.713),
        (-28.334, 0.49, None),  # 40
        (20.098, 2.74, 1.6968),
        (-198.164, d42, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.85, 1.51633),
        (0.0, 1.0, None),  # 45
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
# From surface 42, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[41:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 42, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[41:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 42, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[41:-1])
print(json.dumps(out))
