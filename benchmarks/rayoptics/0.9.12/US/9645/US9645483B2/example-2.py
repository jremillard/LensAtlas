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

POSITIONS = {  # d23, d26, d30, d33
    1: (6.258, 13.347, 3.34, -600.0),
    2: (4.0, 14.899, 4.046, -477.856),
    3: (8.43, 11.886, 2.629, -783.266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (10.6887, 2.256e-05, -2.9271e-08, 5.817e-11, -1.583e-12, 0.0, 0.0),
    27: (0.0, -2.9394e-05, 2.1417e-08, 7.0692e-12, -5.491e-15, 0.0, 0.0),
    28: (0.0, -3.6119e-05, 3.0832e-08, -1.2808e-11, 5.867e-15, 0.0, 0.0),
    31: (3.286, 8.7171e-06, 1.0738e-08, -2.1432e-11, 1.505e-14, -3.712e-18, 0.0),
    32: (-1.0, -2.0641e-06, 1.2327e-08, -9.4443e-12, -4.8984e-15, 9.211e-18, -3.268e-21),
    33: (-1.0, -3.5591e-08, 7.8594e-12, -1.1557e-14, 2.606e-18, -3.308e-22, 1.623e-26),
}  # fmt: skip


def rows(d23, d26, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (0.0, 27.908, 1.51633),  # 1
        (0.0, 0.0, None),
        (37.055, 9.8, 1.497),
        (-75.656, 0.2, None),
        (32.631, 7.2, 1.497),  # 5
        (-252.276, 0.2, None),
        (65.201, 8.0, 1.51633),
        (-26.798, 1.2, 1.90366),
        (51.045, 0.2, None),
        (21.714, 6.7, 1.51633),  # 10
        (-41.577, 1.6, 1.8322),
        (48.533, 1.0, None),
        (27.127, 6.4, 1.54814),
        (-27.127, 0.615, None),
        (-55.052, 1.2, 1.7859),  # 15
        (30.978, 4.669, None),
        (0.0, 6.1, None),
        (147.569, 4.6, 1.76182),
        (-35.372, 4.3, None),
        (73.931, 1.4, 1.79952),  # 20
        (39.245, 24.204, None),
        (50.825, 9.0, 1.60311),
        (682.347, d23, None),
        (1364.149, 7.0, 1.62299),
        (-81.901, 2.5, 1.80518),  # 25
        (-166.443, d26, None),
        (-65.991, 3.5, 1.53116),
        (376.064, 8.951, None),
        (-44.448, 2.8, 1.80518),
        (-102.234, d30, None),  # 30
        (-78.956, 3.5, 1.53116),
        (221.059, 114.717, None),
        (-63.19, d33, "mirror"),  # 33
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
