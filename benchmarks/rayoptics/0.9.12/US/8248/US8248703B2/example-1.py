"""Zoom lens, 7 elements, 5 to 18.18 mm, f/2.08 to 5.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d13, d15
    1: (15.18, 3.17, 3.76),
    2: (4.95, 11.65, 3.4),
    3: (2.0, 20.14, 3.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -0.000138805, 7.17177e-06, -1.2173e-07, 6.89682e-10),
    2: (-1.98273, 0.000751437, -3.27004e-06, 3.37011e-07, -7.59294e-09),
    6: (-0.110011, -0.000184607, 4.36626e-06, 1.83467e-07, 6.15066e-08),
    7: (-3162.0, 0.000401015, -9.2954e-06, 2.35305e-06, -1.99365e-09),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (10581.732, 1.05, 1.84954),  # 1
        (5.636, 2.44, None),
        (10.419, 1.7, 1.92286),
        (21.722, d4, None),
        (0.0, -0.1, None),  # 5
        (6.186, 1.99, 1.6935),
        (119.843, 0.5, None),
        (8.293, 1.74, 1.6968),
        (213.475, 0.53, 1.80518),
        (4.117, 1.42, None),  # 10
        (11.0, 0.96, 1.8061),
        (60.52, 0.76, None),
        (0.0, d13, None),
        (22.53, 1.75, 1.60311),
        (-27.828, d15, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 17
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
