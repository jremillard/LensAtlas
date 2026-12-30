"""Zoom viewfinder, 0.4 to 1.54 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (0.8702, 2.7399, 8.2358),
    2: (5.1539, 1.2401, 5.5131),
    3: (6.4212, 4.6342, 0.7905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.6388, -4.6149e-05, 3.9432e-06, -1.5735e-07, 2.5394e-09),
    4: (-1.1448, -0.0011263, -5.4008e-06, 3.9973e-06, -2.2895e-07),
    7: (-2.8699, -0.0001274, 1.8309e-05, 8.1522e-07, -2.1535e-08),
    8: (0.5654, 0.00033078, -1.2588e-05, 1.6935e-06, -1.0756e-08),
    15: (-7.6631, -1.7836e-05, 1.8823e-06, -6.1586e-08, 1.088e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (16.9921, 2.9342, 1.49241),  # 1
        (-15.3233, d2, None),
        (-14.3065, 0.9, 1.58423),
        (25.5407, d4, None),
        (-7.6471, 0.9, 1.58423),  # 5
        (14.123, d6, None),
        (8.4441, 3.7224, 1.49241),
        (-8.9107, 1.4972, None),
        (37.0838, 15.8, 1.52542),
        (0.0, 3.072, None),  # 10
        (0.0, 1.0, None),
        (26.6283, 28.0, 1.52542),
        (0.0, 1.2471, None),
        (17.6624, 2.3692, 1.49241),
        (-25.3119, 16.5, None),  # 15
        (0.0, 0.0, None),  # 16
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["f3"] = focal_length(build(table[4:6], first=5))
out["f4"] = focal_length(build(table[6:8], first=7))
out["fe"] = focal_length(build(table[11:15], first=12))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
