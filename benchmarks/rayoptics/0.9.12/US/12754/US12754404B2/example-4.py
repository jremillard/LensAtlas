"""Zoom lens, 29 elements, 4.43 to 60.24 mm, f/1.86 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.22  # no value depends on it

POSITIONS = {  # d21, d30, d33, d38
    1: (0.65, 40.91, 13.1, 1.77),
    2: (30.27, 7.47, 17.1, 1.6),
    3: (43.4, 2.95, 2.09, 8.0),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, -1.19621e-06, 5.03102e-06, -3.82397e-07, 4.83452e-08, -3.83715e-09, 1.59416e-10, -2.47278e-12, -7.63677e-15, -2.19296e-15, 1.64471e-16, -2.81837e-18, -2.5291e-20, 1.1926e-21, -9.39669e-24),
    3: (0.0, 2.79304e-06, -3.91833e-06, 7.94989e-07, -1.3693e-07, 1.44093e-08, -8.58604e-10, 2.12004e-11, 6.54807e-13, -7.19102e-14, 2.38917e-15, -2.04972e-17, -1.00159e-18, 3.25713e-20, -3.03481e-22),
    10: (0.0, 0.0, 9.86087e-07, 0.0, 1.91585e-10, 0.0, -9.03646e-13, 0.0, 9.05947e-16, 0.0, -1.75246e-18, 0.0, 2.11271e-21, 0.0, -9.3059e-25),
    34: (-31.123, 0.0, -2.74594e-08, 0.0, -3.90615e-09, 0.0, 2.89026e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d38):
    """Surfaces 1 to 55: radius (0 is flat), thickness, index."""
    return [
        (1164.523, 2.5, 1.83481),  # 1
        (31.806, 16.24, None),
        (116.859, 2.0, 1.83481),
        (73.633, 11.47, None),
        (-91.374, 1.8, 1.83481),  # 5
        (-390.193, 0.15, None),
        (90.685, 4.3, 1.92286),
        (254.377, 2.27, None),
        (188.429, 9.3, 1.603),
        (-84.461, 4.41, None),  # 10
        (683.245, 8.4, 1.43387),
        (-59.788, 0.6, None),
        (-54.986, 1.7, 1.8),
        (-126.219, 0.18, None),
        (167.309, 1.7, 1.9165),  # 15
        (52.053, 13.75, 1.43875),
        (-108.061, 0.4, None),
        (803.874, 8.36, 1.43387),
        (-70.981, 0.4, None),
        (85.474, 8.45, 1.76385),  # 20
        (-205.953, d21, None),
        (55.97, 0.7, 2.001),
        (13.891, 4.7, None),
        (-37.737, 0.7, 1.883),
        (45.092, 0.0, None),  # 25
        (45.092, 6.32, 1.85478),
        (-14.907, 0.7, 1.8515),
        (93.123, 0.71, None),
        (34.631, 3.27, 1.64769),
        (-130.87, d30, None),  # 30
        (-32.995, 0.8, 1.72916),
        (62.73, 2.37, 1.84666),
        (-557.636, d33, None),
        (95.606, 6.09, 1.58913),
        (-48.189, 0.2, None),  # 35
        (112.959, 6.19, 1.48749),
        (-36.699, 1.0, 1.801),
        (-53.579, d38, None),
        (0.0, 3.06, None),
        (-96.913, 3.84, 1.84666),  # 40
        (-46.42, 1.0, 1.83481),
        (-2097.238, 35.5, None),
        (95.809, 4.96, 1.6398),
        (-46.69, 0.77, None),
        (-182.106, 0.9, 1.883),  # 45
        (30.015, 5.03, 1.48749),
        (-128.853, 0.2, None),
        (59.263, 7.7, 1.43875),
        (-21.626, 0.9, 2.001),
        (-69.038, 0.14, None),  # 50
        (132.223, 5.45, 1.48749),
        (-31.625, 4.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, 7.45, None),  # 55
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 52, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[51:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 52, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[51:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 52, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[51:-1])
print(json.dumps(out))
