"""Zoom lens, 20 elements, 3.4 to 33.26 mm, f/1.65 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.17  # no value depends on it

POSITIONS = {  # d6, d13, d21, d30, d40
    1: (0.5, 0.67, 39.48, 9.86, 4.2),
    2: (9.73, 15.64, 15.28, 7.18, 6.88),
    3: (10.5, 27.91, 2.25, 9.86, 4.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    27: (-0.879901, -1.40973e-05, 6.54251e-09, -8.95308e-11),
}  # fmt: skip


def rows(d6, d13, d21, d30, d40):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (85.331, 2.5, 1.883),  # 1
        (31.859, 12.68, None),
        (-228.03, 2.93, 1.92286),
        (-86.36, 3.96, None),
        (-51.285, 1.85, 1.90366),  # 5
        (-156.673, d6, None),
        (100.266, 7.0, 1.804),
        (-74.83, 0.2, None),
        (62.701, 1.49, 2.00069),
        (31.584, 7.01, 1.497),  # 10
        (-226.654, 0.2, None),
        (32.089, 4.2, 1.60311),
        (191.381, d13, None),
        (99.1, 1.0, 1.883),
        (10.315, 3.35, None),  # 15
        (74.292, 0.8, 1.7725),
        (18.909, 2.07, None),
        (-59.384, 0.8, 1.713),
        (65.102, 1.0, None),
        (22.133, 1.98, 1.92286),  # 20
        (115.082, d21, None),
        (0.0, 2.75, None),
        (43.028, 1.29, 1.92286),
        (-159.642, 0.7, None),
        (-128.856, 0.9, 2.00069),  # 25
        (18.938, 5.0, None),
        (20.986, 3.43, 1.68893),
        (-34.495, 3.06, None),
        (-156.327, 0.9, 1.6968),
        (43.583, d30, None),  # 30
        (33.344, 4.0, 1.497),
        (-24.923, 0.5, None),
        (37.517, 1.85, 1.59282),
        (-107.865, 0.68, None),
        (-31.636, 0.8, 2.00069),  # 35
        (26.065, 0.69, None),
        (63.525, 2.32, 1.51633),
        (-29.766, 0.49, None),
        (29.808, 2.57, 1.65844),
        (-48.254, d40, None),  # 40
        (0.0, 20.0, 1.58913),
        (0.0, 3.85, 1.51633),
        (0.0, 1.0, None),  # 43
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
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[39:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[39:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[39:-1])
print(json.dumps(out))
