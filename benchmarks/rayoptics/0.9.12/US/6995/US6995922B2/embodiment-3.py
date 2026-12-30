"""Zoom lens, 9 elements, 4.031 to 8.316 mm, f/2.86 to 3.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d22
    1: (0.97877, 8.08267, 6.98154, 2.33475, -0.000218),
    2: (4.88617, 4.1396, 4.99531, 4.3565, -0.03569),
    3: (7.54335, 1.54359, 1.58245, 7.70831, 0.025354),
    4: (3.03191, 6.02102, 6.13474, 3.19006, -0.008777),
    5: (6.66777, 2.38741, 3.71309, 5.60946, -0.006606),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00075265, -6.9661e-06, 5.7692e-08),
    3: (0.0, -0.00034162, 9.098e-07, 1.702e-08),
    5: (0.0, 0.0013095, 7.7957e-06, -2.9497e-07),
    6: (0.0, 0.00042459, 3.343e-05, -8.8443e-07),
    10: (0.0, -0.0013437, -2.0825e-05, 4.7918e-07),
    12: (0.0, 0.0005195, 2.8718e-05, 8.6755e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-9.315, 8.8552, 1.84666),  # 1
        (0.0, 0.15, None),
        (13.0658, 2.5, 1.834),
        (-27.9677, d4, None),
        (-7.2074, 0.8, 1.7432),  # 5
        (10.78, 0.3, None),
        (20.7085, 1.4, 1.84666),
        (-23.7899, d8, None),
        (0.0, d9, None),
        (13.22, 3.9944, 1.6935),  # 10
        (-7.4732, 0.15, None),
        (10.1483, 2.3583, 1.58913),
        (-153.7008, 0.7, 1.84666),
        (4.5673, d14, None),
        (9.2793, 2.0, 1.48749),  # 15
        (-19.5419, 1.97979, None),
        (88.5519, 1.1, 1.68893),
        (0.0, 0.1, 1.51633),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 1.0, None),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
