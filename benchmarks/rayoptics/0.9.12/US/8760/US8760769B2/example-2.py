"""Zoom lens, 5 elements, 4.485 to 17.467 mm, f/2.605 to 5.241. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 16.3, 3.2),
    2: (6.595, 3.727, 10.177),
    3: (3.17, 1.583, 15.747),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3232422, 0.0001579793, -3.11378e-07, 3.276658e-09, 3.59564e-11, 0.0, 0.0, 0.0),
    2: (-0.05487345, 1.561082e-05, 3.196792e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.0, -0.0006620709, -2.401432e-05, -1.126251e-06, 3.272483e-08, 2.891937e-09, -1.845412e-11, 0.0),
    6: (0.5, -0.0009941032, -4.425167e-05, 3.365067e-07, 8.68514e-08, 0.0, 0.0, 0.0),
    10: (-0.7513911, 0.0008051168, -5.649812e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-0.1729905, 0.0, 2.246011e-07, 6.870985e-08, 2.600986e-08, 0.0, 0.0, 0.0),
    12: (-1.886715, 5.796865e-05, -3.768984e-07, -1.083125e-06, -2.964459e-07, 0.0, 0.0, 0.0),
    13: (0.9478743, 0.00130917, 0.00015306, -3.04622e-06, -2.988755e-07, 1.046141e-07, -1.838972e-09, -3.830619e-09),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (18.252, 0.8, 1.5247),  # 1
        (8.793, 5.13, None),
        (0.0, 10.1, 1.713),
        (0.0, d4, None),
        (15.773, 1.5, 1.585),  # 5
        (-143.706, 0.7, None),
        (-9.022, 0.7, 1.618),
        (21.266, d8, None),
        (0.0, 0.15, None),
        (3.837, 2.4, 1.497),  # 10
        (-14.744, 0.07, None),
        (8.788, 0.7, 1.585),
        (4.171, d13, None),
        (0.0, 0.3, 1.51633),
        (0.0, 6.9336, None),  # 15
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
