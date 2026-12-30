"""Zoom lens, 13 elements, 4.43 to 200 mm, f/2.98 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d23, d27
    1: (0.65, 29.76, 10.31, 4.1, 0.91, 4.83, 3.06),
    2: (13.86, 7.33, 10.38, 3.98, 0.99, 4.74, 11.37),
    3: (57.78, 1.05, 0.35, 9.1, 3.94, 19.26, 2.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.278153, -5.03877e-06, -2.10411e-06, -9.2274e-08),
    14: (0.0, 0.000260464, -8.61164e-06, 0.0),
    17: (0.0, 0.000215241, -9.46935e-06, 0.0),
    18: (0.0, 0.000150934, -2.17869e-06, 0.0),
    24: (0.0, -6.15845e-06, 6.46551e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d23, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (99.904, 1.2, 1.834),  # 1
        (43.685, 5.2, 1.497),
        (-148.399, 0.05, None),
        (36.292, 3.4, 1.48749),
        (112.594, d5, None),  # 5
        (305.621, 0.6, 1.83481),
        (7.797, 4.4, None),
        (-19.977, 0.5, 1.804),
        (49.748, 0.05, None),
        (19.389, 1.93, 1.94595),  # 10
        (329.425, d11, None),
        (0.0, d12, None),
        (8.821, 2.75, 1.4971),
        (-34.109, 2.57, None),
        (25.932, 0.4, 1.8061),  # 15
        (9.215, 0.6, None),
        (15.419, 2.8, 1.4971),
        (-20.481, 0.0, None),
        (0.0, d19, None),
        (-18.008, 0.4, 1.5348),  # 20
        (22.324, d21, None),
        (24.57, 1.0, 1.90366),
        (44.064, d23, None),
        (20.783, 2.9, 1.5316),
        (-13.545, 0.3, None),  # 25
        (-13.276, 0.5, 1.6354),
        (-31.868, d27, None),
        (0.0, 1.0, 1.51633),
        (0.0, 1.0, None),  # 29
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
