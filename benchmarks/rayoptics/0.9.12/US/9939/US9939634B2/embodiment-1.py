"""Zoom lens, 12 elements, 5.13 to 68.25 mm, f/3.02 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d18, d20, d23
    1: (0.94, 15.81, 1.9, 2.5, 6.53),
    2: (10.25, 3.51, 2.78, 1.09, 16.85),
    3: (22.87, 0.71, 2.98, 20.42, 6.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-2.35333, 0.00149919, -2.81439e-06, 3.23263e-07, 1.76871e-08),
    12: (1.29966, -0.00103059, -8.43554e-05, 5.54525e-06, -7.59601e-07),
    13: (212.676, -0.000361241, -6.62061e-05, 4.12821e-06, -5.75474e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (47.542, 0.9, 1.84666),  # 1
        (28.475, 2.74, 1.497),
        (2493.581, 0.2, None),
        (26.865, 2.17, 1.6968),
        (136.341, d5, None),  # 5
        (2436.982, 1.03, 1.85135),
        (5.904, 2.56, None),
        (-12.706, 0.6, 1.804),
        (37.693, 0.2, None),
        (14.605, 1.37, 1.94595),  # 10
        (-215.216, d11, None),
        (7.944, 1.38, 1.58313),
        (-59.91, 0.86, None),
        (0.0, 1.39, None),
        (10.467, 0.6, 1.94595),  # 15
        (6.384, 0.53, None),
        (19.59, 1.37, 1.60311),
        (-18.355, d18, None),
        (452.291, 0.5, 1.48749),
        (31.753, d20, None),  # 20
        (16.612, 1.44, 1.6968),
        (153.432, 0.6, 1.72825),
        (51.937, d23, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.88, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
