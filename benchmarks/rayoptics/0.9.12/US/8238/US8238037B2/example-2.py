"""Zoom lens, 13 elements, 4.64 to 83.57 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d24, d27, d30
    1: (0.9, 30.7, 16.25, 2.24, 4.46, 4.1, 0.008966),
    2: (35.52, 6.36, 2.11, 6.11, 7.0, 8.88, -0.001404),
    3: (43.01, 1.99, 2.82, 2.27, 16.51, 4.86, 0.014886),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    15: (-0.690664, -3.93291e-08, 0.0, -4.98565e-08, 0.0, -4.26333e-10),
    16: (-219.665, 6.85141e-07, 0.0, -8.23653e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d24, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (55.253, 1.75, 2.00069),  # 1
        (39.845, 6.2, 1.497),
        (-1552.738, 0.2, None),
        (42.719, 3.75, 1.60311),
        (133.123, d5, None),  # 5
        (89.992, 1.1, 1.883),
        (11.839, 2.84, None),
        (59.599, 0.9, 1.84666),
        (12.057, 3.79, None),
        (-23.709, 0.8, 1.83481),  # 10
        (200.118, 0.1, None),
        (29.455, 3.0, 1.92286),
        (-38.878, d13, None),
        (0.0, d14, None),
        (14.23, 3.15, 1.58313),  # 15
        (-105.52, 5.65, None),
        (82.788, 0.7, 1.84666),
        (13.314, 0.38, None),
        (19.886, 2.2, 1.713),
        (-33.781, d20, None),  # 20
        (0.0, 0.6, None),
        (0.0, 1.95, None),
        (416.826, 0.7, 1.48749),
        (30.733, d24, None),
        (16.298, 3.25, 1.713),  # 25
        (-22.586, 0.7, 1.84666),
        (-339.548, d27, None),
        (0.0, 1.94, 1.51633),
        (0.0, 2.0, None),
        (0.0, d30, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
