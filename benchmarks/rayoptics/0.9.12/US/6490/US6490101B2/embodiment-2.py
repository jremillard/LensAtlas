"""Lens with several focus positions, 11 elements, 36 to 37.11 mm, f/3.6 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d20
    1: (1e10, 11.587, 57.80018),
    2: (1436.048, 10.619, 58.76861),
    3: (178.3212, 3.613, 65.77411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.629e-06, -6.085e-09, -5.376e-12, -1.712e-14),
    20: (0.0, 7.477e-06, 8.373e-09, 2.271e-11, 0.0),
}  # fmt: skip


def rows(d12, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (55.872, 2.2, 1.7725),  # 1
        (22.752, 9.124, None),
        (49.667, 2.0, 1.72916),
        (24.42, 0.4, 1.527),
        (20.123, 12.359, None),  # 5
        (55.753, 5.617, 1.7552),
        (-451.787, 1.938, None),
        (-109.206, 9.637, 1.51454),
        (-23.786, 1.529, 1.804),
        (-288.733, 0.612, None),  # 10
        (-219.543, 8.696, 1.51823),
        (-29.006, d12, None),
        (36.089, 7.0, 1.48749),
        (-61.299, 1.5, 1.84666),
        (-129.668, 8.939, None),  # 15
        (0.0, 13.27, None),
        (209.027, 1.3, 1.80518),
        (55.163, 0.571, None),
        (115.405, 2.92, 1.58636),
        (-88.669, d20, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
