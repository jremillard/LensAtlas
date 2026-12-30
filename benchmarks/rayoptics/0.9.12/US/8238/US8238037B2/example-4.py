"""Zoom lens, 10 elements, 5.15 to 25.3 mm, f/2.88 to 5.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d11, d18, d20
    1: (0.54, 14.0, 5.1, 3.32),
    2: (9.67, 2.07, 10.71, 6.38),
    3: (16.72, 0.78, 18.05, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.39986, 0.000741739, 1.38513e-05, 2.0876e-06, -3.31775e-08),
    13: (-75.9546, 0.00039986, 3.09417e-05, 1.68894e-06, 0.0),
}  # fmt: skip


def rows(d3, d11, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (25.484, 1.1, 1.84666),  # 1
        (17.456, 3.7, 1.7725),
        (94.999, d3, None),
        (23.36, 0.8, 1.883),
        (7.975, 2.0, None),  # 5
        (29.815, 0.8, 1.883),
        (7.279, 2.5, None),
        (-36.049, 0.8, 1.70154),
        (43.357, 0.58, None),
        (14.511, 1.6, 1.92286),  # 10
        (110.9, d11, None),
        (8.082, 2.0, 1.58313),
        (-34.575, 2.01, None),
        (0.0, 1.67, None),
        (-13.537, 0.6, 1.84666),  # 15
        (11.671, 0.1, None),
        (22.475, 1.8, 1.804),
        (-8.649, d18, None),
        (10.694, 1.31, 1.51742),
        (22.25, d20, None),  # 20
        (0.0, 1.94, 1.51633),
        (0.0, 2.0, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
