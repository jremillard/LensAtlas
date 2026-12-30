"""Zoom lens, 9 elements, 6.63 to 44.55 mm, f/3.3 to 5.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.64, 12.81, 2.87, 5.25),
    2: (0.68, 8.49, 10.65, 4.94),
    3: (12.83, 1.66, 13.7, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.59974e-05, -4.42324e-08, 1.8441e-10, -3.58654e-13),
    4: (0.0, 5.75994e-05, -9.85323e-07, 9.63724e-08, -1.08278e-09),
    5: (0.0, -0.000249956, 7.63525e-06, -6.41552e-07, 2.1127e-08),
    11: (0.0, -0.00107374, 5.5266e-06, -2.37896e-06, 1.85262e-07),
    12: (0.0, 0.000477468, 1.87922e-05, -1.97636e-06, 2.42875e-07),
    16: (0.0, 2.46144e-05, 2.2961e-05, -3.04556e-06, 5.72624e-08),
    17: (0.0, 8.68126e-21, 7.52396e-06, -2.43406e-06, 4.93919e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (23.006, 0.8, 1.92286),  # 1
        (15.977, 3.0, 1.6935),
        (-62.704, d3, None),
        (-22.989, 0.9, 1.83481),
        (8.008, 1.39, None),  # 5
        (10.182, 1.98, 1.92286),
        (62.378, 0.73, None),
        (-23.718, 0.6, 1.883),
        (25.162, d9, None),
        (0.0, 0.14, None),  # 10
        (5.027, 2.2, 1.497),
        (-12.074, 0.1, None),
        (7.9, 1.95, 1.51633),
        (33.216, 0.69, 1.6668),
        (3.627, d15, None),  # 15
        (24.0, 1.97, 1.6935),
        (-26.936, d17, None),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
