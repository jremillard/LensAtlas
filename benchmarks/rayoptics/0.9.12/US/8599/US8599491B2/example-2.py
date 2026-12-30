"""Zoom lens, 11 elements, 5.07 to 34.27 mm, f/4.6 to 6.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22
    1: (0.31, 8.69, 4.36, 5.3, 3.39),
    2: (4.71, 4.28, 1.42, 8.66, 2.98),
    3: (8.71, 0.3, 0.44, 4.22, 8.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.238, 9.12122e-05, 0.0, 0.0),
    10: (0.0, -0.000555094, -4.10307e-06, 0.0),
    15: (0.0, -0.000196098, 0.0, 0.0),
    17: (-0.714, 0.00055958, -7.37981e-06, 0.0),
    20: (0.0, 0.00264723, 0.000130494, 2.02589e-05),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (100.0, 0.6, 1.84666),  # 1
        (12.773, 1.9, None),
        (0.0, 8.5, 1.883),
        (0.0, 0.1, None),
        (47.513, 1.59, 1.497),  # 5
        (-15.875, 0.1, None),
        (14.242, 1.55, 1.6516),
        (-43.375, d8, None),
        (-34.073, 0.3, 1.8061),
        (5.225, 1.27, None),  # 10
        (-11.529, 0.5, 1.7725),
        (9.772, 1.08, 1.92286),
        (-59.5, d13, None),
        (0.0, 0.5, None),
        (7.877, 0.83, 1.7432),  # 15
        (15.992, d16, None),
        (4.468, 3.5, 1.497),
        (-12.269, 0.1, None),
        (12.491, 0.5, 1.84666),
        (4.991, d20, None),  # 20
        (-26.168, 0.5, 1.84666),
        (20.05, d22, None),
        (11.138, 2.59, 1.52542),
        (-12.189, 0.3, None),
        (0.0, 1.55, 1.51633),  # 25
        (0.0, 0.34, None),  # 26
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
