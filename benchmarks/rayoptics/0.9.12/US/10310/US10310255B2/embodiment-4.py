"""Zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.06 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.77  # no value depends on it

POSITIONS = {  # d3, d9, d17, d20, d22, d24
    1: (1.07, 26.32, 3.0, 5.29, 2.75, 7.28),
    2: (6.74, 8.38, 7.89, 2.8, 2.59, 16.79),
    3: (29.5, 0.3, 10.84, 4.19, 2.5, 24.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -3.11993e-06, -1.04135e-08, 3.77325e-10, 0.0),
    11: (0.0, 2.38275e-05, -6.90804e-09, 0.0, 0.0),
    16: (0.0, 3.00443e-05, 9.1974e-09, 1.16771e-08, 0.0),
    18: (0.0, -6.91808e-06, 3.15669e-07, -3.00652e-09, 0.0),
    24: (0.0, -5.8681e-06, 7.17359e-08, -2.50306e-10, -8.26182e-13),
}  # fmt: skip


def rows(d3, d9, d17, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (60.712, 1.4, 1.92286),  # 1
        (45.17, 5.03, 1.7725),
        (722.3, d3, None),
        (5825.642, 1.1, 1.83481),
        (15.973, 7.67, None),  # 5
        (-34.362, 0.9, 1.72916),
        (1116.471, 0.1, None),
        (39.874, 2.18, 1.95906),
        (210.086, d9, None),
        (16.017, 4.34, 1.7433),  # 10
        (206.851, 0.47, None),
        (13.055, 3.4, 1.497),
        (35.589, 0.6, 1.84666),
        (10.762, 1.92, None),
        (28.934, 1.88, 1.55332),  # 15
        (-105.959, 1.4, None),
        (0.0, d17, None),
        (65.875, 0.8, 1.85135),
        (17.641, 1.11, 1.80809),
        (27.098, d20, None),  # 20
        (28.494, 3.88, 1.6968),
        (-38.147, d22, None),
        (-27.169, 1.2, 1.85135),
        (-160.238, d24, None),
        (0.0, 1.03, 1.51633),  # 25
        (0.0, 1.49, None),
        (0.0, 0.92, 1.51633),
        (0.0, 0.5, None),  # 28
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
