"""Zoom lens, 13 elements, 5.12 to 119.63 mm, f/2.75 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d24, d26, d28
    1: (0.7, 24.81, 7.85, 4.39, 7.58, 1.004604),
    2: (15.45, 12.59, 4.64, 7.56, 11.05, 1.002257),
    3: (44.85, 2.88, 1.18, 27.58, 4.44, 1.033127),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.0830991, 1.64759e-05, 1.88717e-07, 1.53904e-09, 0.0),
    15: (-0.282137, -0.000146812, 3.6627e-07, -9.25941e-08, 2.12024e-09),
}  # fmt: skip


def rows(d5, d13, d14, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (76.853, 1.8, 1.8061),  # 1
        (37.763, 6.25, 1.497),
        (-701.616, 0.2, None),
        (36.812, 4.1, 1.60311),
        (146.181, d5, None),  # 5
        (30.428, 1.0, 1.883),
        (11.277, 2.1, None),
        (48.826, 0.8, 1.883),
        (8.394, 3.6, None),
        (-22.994, 0.7, 1.8061),  # 10
        (316.236, 0.2, None),
        (20.671, 2.4, 1.92286),
        (-91.802, d13, None),
        (0.0, d14, None),
        (8.949, 3.2, 1.58313),  # 15
        (-28.863, 2.7, None),
        (80.993, 0.7, 1.8061),
        (8.343, 0.5, None),
        (13.373, 0.7, 2.00069),
        (7.527, 2.7, 1.71999),  # 20
        (-30.782, 0.4, None),
        (-61.127, 0.7, 1.6968),
        (40.314, 0.3, None),
        (0.0, d24, None),
        (16.45, 1.8, 1.58313),  # 25
        (-242.919, d26, None),
        (0.0, 1.0, 1.51633),
        (0.0, d28, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
