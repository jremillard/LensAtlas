"""Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (16.26, 3.56, 1.91),
    2: (4.88, 8.19, 2.72),
    3: (0.15, 20.43, 2.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000370142, -5.24195e-06, 1.62108e-08, 0.0, 0.0),
    2: (-2.323, 0.00050496, 3.38435e-05, -8.47291e-07, 1.13025e-08, -1.90255e-10),
    3: (-1.594, -0.000599201, 2.5139e-05, -2.31343e-07, 0.0, 0.0),
    4: (-1.903, -0.000519246, 1.32864e-05, -1.75751e-07, 0.0, 0.0),
    6: (0.0, -0.000184377, 5.16691e-06, 5.70849e-08, 0.0, 0.0),
    9: (0.0, 0.00182713, 7.76894e-05, 1.4505e-05, 0.0, 0.0),
    14: (0.0, -0.00175207, 6.55286e-05, -6.75366e-06, 3.32586e-07, 0.0),
    15: (0.0, 0.00100598, -0.000195585, 6.91879e-06, -7.38228e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-35.617, 0.8, 1.85135),  # 1
        (6.301, 1.48, None),
        (9.61, 1.71, 2.0018),
        (22.042, d4, None),
        (0.0, 0.0, None),  # 5
        (5.145, 2.06, 1.85135),
        (14.031, 0.87, 2.00069),
        (3.875, 2.23, 1.62263),
        (-105.851, 0.5, None),
        (0.0, d10, None),  # 10
        (-120.0, 0.6, 1.883),
        (20.665, 2.0, 1.7859),
        (-13.109, d13, None),
        (-9.8, 0.9, 1.5254),
        (-28.539, 0.1, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 19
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
