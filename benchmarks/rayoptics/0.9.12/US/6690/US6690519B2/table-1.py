"""Zoom lens, 16 elements, 29 to 290 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d21, d24, d29
    1: (1.97, 26.81, 3.88, 8.7, 38.65),
    2: (26.23, 14.11, 5.41, 3.06, 70.21),
    3: (68.75, 1.96, 5.89, 0.9, 90.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.7479e-06, -1.2214e-08, 3.2474e-11, -7.0083e-14),
    19: (0.0, -8.6221e-06, -1.1082e-08, -6.6653e-11, -2.1364e-13),
    27: (0.0, -4.7686e-05, -8.5624e-08, 2.8035e-10, -3.1648e-13),
}  # fmt: skip


def rows(d6, d15, d21, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (128.146, 1.8, 1.84666),  # 1
        (79.406, 0.2, None),
        (76.212, 8.07, 1.497),
        (-806.955, 0.2, None),
        (79.792, 4.78, 1.72916),  # 5
        (190.48, d6, None),
        (69.58, 0.1, 1.527),
        (62.656, 1.0, 1.83481),
        (18.234, 7.2, None),
        (-40.346, 0.9, 1.7725),  # 10
        (67.752, 0.1, None),
        (35.338, 5.25, 1.84666),
        (-45.036, 1.23, None),
        (-26.795, 0.9, 1.816),
        (9255.889, d15, None),  # 15
        (0.0, 1.1, None),
        (23.562, 5.41, 1.618),
        (-71.781, 0.99, None),
        (39.03, 4.5, 1.58636),
        (-31.856, 0.9, 1.84666),  # 20
        (142.435, d21, None),
        (-46.02, 2.46, 1.80518),
        (-21.747, 0.8, 1.804),
        (-170.299, d24, None),
        (30.655, 4.77, 1.53172),  # 25
        (-30.655, 1.83, None),
        (-46.552, 0.4, 1.527),
        (-28.95, 0.9, 1.83481),
        (88.873, d29, None),  # 29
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
