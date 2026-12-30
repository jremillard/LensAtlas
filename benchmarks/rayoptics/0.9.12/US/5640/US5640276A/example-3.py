"""Zoom lens, 13 elements, 39.1 to 145.5 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18, d22, d26
    1: (5.0, 15.856, 2.284, 7.0),
    2: (22.9, 6.813, 8.909, 22.3),
    3: (26.726, 1.5, 10.111, 65.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 1.566e-05, 1.5389e-08, -3.4018e-10, 2.3221e-12),
    21: (0.0, -6.9516e-06, -3.7838e-08, 1.8367e-10, -1.5531e-12),
    25: (0.0, 7.9001e-06, 1.7288e-08, -7.5567e-11, 5.2462e-13),
}  # fmt: skip


def rows(d4, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (43.715, 2.0, 1.84666),  # 1
        (31.765, 0.92, None),
        (27.271, 5.0, 1.51454),
        (270.861, d4, None),
        (-30.087, 1.3, 1.883),  # 5
        (18.532, 1.69, None),
        (33.819, 3.5, 1.84666),
        (-59.01, 1.45, None),
        (-27.1, 1.2, 1.72916),
        (-35.02, 2.12, None),  # 10
        (0.0, 1.7, None),
        (78.901, 3.0, 1.56732),
        (-54.294, 0.2, None),
        (33.537, 3.0, 1.56732),
        (-71.253, 0.65, None),  # 15
        (481.571, 1.5, 1.80518),
        (16.31, 6.0, 1.51633),
        (-21.356, d18, None),
        (-45.354, 3.5, 1.76182),
        (-25.294, 2.05, None),  # 20
        (-30.857, 1.8, 1.804),
        (66.142, d22, None),
        (323.314, 3.5, 1.76182),
        (-47.62, 1.8, None),
        (-26.644, 2.0, 1.804),  # 25
        (330.698, d26, None),  # 26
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
