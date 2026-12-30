"""Projection system with a curved mirror, 16 lenses, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d25, d27, d29, d34
    1: (4.755, 4.352, 9.441, 9.605, -600.0),
    2: (3.0, 4.525, 9.999, 10.637, -477.149),
    3: (7.484, 4.077, 8.6, 8.0, -965.647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (8.491, 2.381e-05, -2.7617e-08, 7.3583e-11, -1.6253e-12, 0.0, 0.0),
    28: (0.0, -2.2316e-05, 2.2734e-08, -4.5621e-13, -3.2241e-15, 0.0, 0.0),
    29: (0.0, -2.7067e-05, 2.7682e-08, -1.3421e-11, 4.8281e-15, 0.0, 0.0),
    32: (3.286, 7.8719e-06, 7.6243e-09, -1.773e-11, 1.183e-14, -3.5862e-18, 0.0),
    33: (-1.0, -4.1533e-06, 1.402e-08, -1.4527e-11, 3.9283e-15, 6.4862e-19, -4.7423e-22),
    34: (-1.0, 2.152e-08, -1.6548e-11, -3.9293e-15, 1.1016e-18, -1.6702e-22, 8.8464e-27),
}  # fmt: skip


def rows(d23, d25, d27, d29, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 27.908, 1.51633),  # 1
        (0.0, 0.0, None),
        (37.352, 8.37, 1.497),
        (-188.886, 0.2, None),
        (40.133, 7.8, 1.497),  # 5
        (-107.927, 0.2, None),
        (39.972, 9.6, 1.51633),
        (-27.269, 1.2, 1.90366),
        (45.185, 0.2, None),
        (20.231, 6.8, 1.51633),  # 10
        (-50.619, 1.6, 1.854),
        (44.398, 1.0, None),
        (26.711, 6.4, 1.54814),
        (-27.369, 0.993, None),
        (-52.197, 1.2, 1.7859),  # 15
        (31.38, 4.0, None),
        (0.0, 5.983, None),
        (154.166, 4.6, 1.76182),
        (-33.612, 4.417, None),
        (84.073, 1.4, 1.79952),  # 20
        (39.701, 23.679, None),
        (52.874, 9.003, 1.58913),
        (-1797.154, d23, None),
        (503.924, 8.0, 1.6516),
        (-74.678, d25, None),  # 25
        (-54.448, 2.5, 1.80518),
        (-125.972, d27, None),
        (-68.996, 3.5, 1.53116),
        (199.971, d29, None),
        (-124.398, 2.8, 1.80518),  # 30
        (-2228.264, 2.0, None),
        (-95.654, 3.5, 1.53116),
        (139.37, 116.0, None),
        (-61.338, d34, "mirror"),  # 34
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
