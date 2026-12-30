"""Zoom lens, 10 elements, 5.086 to 58.579 mm, f/3.257 to 6.300. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d10, d16, d18
    1: (0.3, 13.62, 3.113, 4.596),
    2: (9.064, 6.523, 13.737, 3.991),
    3: (19.281, 2.459, 17.431, 4.119),
    4: (20.197, 1.685, 17.65, 4.015),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.55615e-06, -3.58742e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.00132033, 2.12952e-05, -1.78021e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00271239, 2.66916e-05, -1.6384e-08, 0.0, 0.0),
    8: (0.0, -0.00127786, 2.66916e-05, -1.6384e-08, 0.0, 0.0),
    12: (0.0, -0.000475567, -1.36226e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.00040786, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    17: (0.0, -1.35928e-06, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, -4.46926e-05, -2.76328e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (20.0151, 0.9, 1.94595),  # 1
        (16.5455, 3.8, 1.59201),
        (-608.4103, d3, None),
        (50.2354, 0.8, 1.883),
        (5.9863, 3.2849, None),  # 5
        (5620.2668, 0.7, 1.6935),
        (6.1973, 0.85, 1.63387),
        (13.295, 0.3, None),
        (11.153, 1.79, 1.92286),
        (18.9979, d10, None),  # 10
        (0.0, -0.1, None),
        (6.1358, 3.32, 1.59201),
        (-13.3699, 0.14, None),
        (6.9314, 1.88, 1.497),
        (-8.5935, 0.39, 1.61293),  # 15
        (3.8417, d16, None),
        (58542.8664, 2.72, 1.53071),
        (-11.2254, d18, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
