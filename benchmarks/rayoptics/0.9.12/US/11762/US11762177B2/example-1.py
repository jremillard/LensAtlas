"""Zoom lens, 18 elements, 4.2 to 166 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.21  # no value depends on it

POSITIONS = {  # d7, d15, d16, d27, d30, d33
    1: (0.6, 41.29, 16.33, 2.5, 2.1, 5.477694),
    2: (33.23, 8.66, 7.24, 9.57, 4.11, 5.476221),
    3: (40.4, 1.49, 1.4, 5.36, 14.17, 5.456336),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.876433, 7.71609e-05, 4.45837e-07, 3.45861e-09),
    20: (0.0, 0.000134956, -3.45989e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (325.716, 1.6, 1.83481),  # 1
        (39.73, 7.36, 1.497),
        (-194.129, 0.15, None),
        (43.649, 5.18, 1.497),
        (-579.228, 0.1, None),  # 5
        (42.023, 3.56, 1.497),
        (164.028, d7, None),
        (172.944, 0.8, 1.83481),
        (8.884, 3.62, None),
        (-136.311, 0.6, 1.804),  # 10
        (26.823, 2.02, None),
        (-22.875, 0.6, 1.7725),
        (159.645, 0.09, None),
        (28.832, 1.99, 1.95906),
        (-67.514, d15, None),  # 15
        (0.0, d16, None),
        (13.319, 4.49, 1.497),
        (62.84, 3.9, None),
        (10.496, 5.12, 1.497),
        (399.925, 0.92, None),  # 20
        (-44.767, 0.7, 1.83481),
        (10.801, 0.73, None),
        (17.475, 0.6, 1.834),
        (11.18, 3.33, 1.497),
        (-34.733, 1.77, None),  # 25
        (12.068, 2.6, 1.497),
        (-69.252, d27, None),
        (-2773.781, 1.21, 1.95906),
        (-18.877, 0.4, 1.90525),
        (9.637, d30, None),  # 30
        (11.446, 0.6, 1.84666),
        (7.097, 4.84, 1.71999),
        (-29.99, d33, None),  # 33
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
