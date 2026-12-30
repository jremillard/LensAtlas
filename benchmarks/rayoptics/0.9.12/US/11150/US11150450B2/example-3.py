"""Zoom lens, 17 elements, 19.054 to 269.023 mm, f/3.59 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27, d30
    1: (2.195, 31.024, 1.576, 6.519, 1.946, 33.367006),
    2: (34.75, 8.704, 5.236, 2.859, 6.874, 57.960121),
    3: (74.033, 1.313, 5.683, 2.411, 1.979, 86.912891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 8.3141e-06, 2.6197e-07, -2.3415e-09, 2.7561e-11, -4.8706e-14),
    15: (0.0, 4.0478e-05, 2.691e-07, -1.4156e-09, 2.0868e-11, 0.0),
    22: (0.0, -8.5868e-06, 1.4215e-08, -7.7408e-10, 4.8772e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (119.416, 1.576, 1.84666),  # 1
        (81.018, 9.202, 1.48749),
        (-631.073, 0.131, None),
        (72.794, 6.373, 1.497),
        (237.399, d5, None),  # 5
        (73.84, 1.182, 1.8042),
        (16.196, 8.369, None),
        (-36.393, 1.182, 1.8042),
        (70.91, 0.131, None),
        (33.577, 5.503, 1.84666),  # 10
        (-43.002, 2.194, None),
        (-24.829, 1.182, 1.7725),
        (-728.871, d13, None),
        (20.895, 3.932, 1.58313),
        (107.358, 2.765, None),  # 15
        (0.0, 1.875, None),
        (62.543, 1.182, 1.84666),
        (21.979, 5.59, 1.497),
        (-28.59, d19, None),
        (-107.103, 1.182, 1.7725),  # 20
        (14.42, 3.631, 1.68893),
        (56.596, d22, None),
        (181.524, 2.952, 1.72342),
        (-35.387, 0.131, None),
        (22.815, 5.173, 1.48749),  # 25
        (-32.56, 1.313, 1.84666),
        (-565.582, d27, None),
        (229.926, 1.966, 1.80518),
        (-62.513, 1.182, 1.7725),
        (31.846, d30, None),  # 30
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
