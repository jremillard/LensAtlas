"""Zoom lens, 9 elements, 5.1 to 49.16 mm, f/3.21 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d8, d14, d17
    1: (0.18, 16.12, 2.71, 4.21),
    2: (3.4, 12.18, 8.0, 3.45),
    3: (8.39, 8.48, 11.47, 3.82),
    4: (12.86, 5.59, 14.8, 3.48),
    5: (16.21, 1.72, 16.62, 3.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.42966e-06, -1.39631e-09, -1.8325e-10, 1.0925e-12),
    4: (0.0, 1.82511e-05, 1.01175e-07, -2.98947e-09, 0.0),
    5: (0.42, 5.25802e-05, 6.14527e-06, -3.73155e-07, 9.45056e-09),
    8: (0.0, -0.000362054, 1.24874e-07, -1.06766e-07, -2.94196e-09),
    10: (0.0, -0.000573729, -4.44838e-06, -2.33375e-06, 1.73331e-07),
    11: (0.0, 0.000393312, 3.45965e-06, -3.57062e-06, 3.52884e-07),
    15: (0.0, 4.5165e-05, -3.0579e-06, 0.0, 0.0),
    16: (0.0, 0.000102788, -5.60166e-06, 5.10869e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (23.15, 0.8, 2.10225),  # 1
        (18.554, 3.5, 1.6935),
        (-123.339, d3, None),
        (-90.927, 0.8, 1.83481),
        (7.048, 2.48, None),  # 5
        (-1266.286, 1.64, 2.10225),
        (-20.159, 0.8, 1.83481),
        (45.98, d8, None),
        (0.0, 0.3, None),
        (5.509, 2.74, 1.6935),  # 10
        (-20.746, 0.02, None),
        (5.15, 1.46, 1.497),
        (21.65, 0.4, 2.0033),
        (3.456, d14, None),
        (46.848, 3.28, 1.76802),  # 15
        (-14.048, 0.0, None),
        (0.0, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
