"""Zoom lens, 13 elements, 1 to 39 mm, f/1.69 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d15, d18, d22
    1: (0.38095, 14.35319, 3.32261, 1.79302),
    2: (13.06149, 1.67256, 1.73878, 3.37693),
    3: (14.35356, 0.38095, 4.18323, 0.93203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.27e-05, 9.63e-08, 2.87e-09, -4.03e-11),
    17: (0.0, -0.00169, -0.00132, -6.14e-05, 1.72e-05),
    18: (0.0, -0.000808, -0.00171, 2.71e-05, 1.71e-05),
    19: (0.0, -0.00419, 0.000107, -0.000158, 3.44e-05),
}  # fmt: skip


def rows(d10, d15, d18, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (50.4272, 0.7143, 1.58913),  # 1
        (23.1849, 3.8095, None),
        (34.5194, 1.4285, 1.65844),
        (-78.6878, 0.0476, None),
        (16.8966, 0.452, 1.84666),  # 5
        (11.4598, 1.9047, 1.4565),
        (-31.6475, 0.3809, 1.5168),
        (164.8605, 0.0476, None),
        (11.8892, 1.2455, 1.6935),
        (19.4598, d10, None),  # 10
        (34.0912, 0.314, 1.883),
        (3.254, 1.4285, None),
        (-5.0131, 0.1905, 1.7725),
        (3.6344, 0.8444, 1.84666),
        (-64.4255, d15, None),  # 15
        (0.0, 0.6905, None),
        (4.7618, 0.807, 1.58313),
        (13.452, d18, None),
        (5.8528, 0.5562, 1.58313),
        (-9.7289, 0.2143, 1.84666),  # 20
        (5.8251, 0.7084, 1.72342),
        (-5.7626, d22, None),
        (0.0, 1.5178, 1.5168),
        (0.0, 0.5714, None),
        (0.0, 0.2048, 1.55232),  # 25
        (0.0, 0.3809, None),
        (0.0, 0.3571, 1.55671),
        (0.0, 0.3851, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
