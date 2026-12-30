"""Zoom viewfinder with a picture inside, 7 elements, 0.394 to 1.049 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.2666, 0.8, 5.3399),
    2: (5.9354, 5.622, 2.8492),
    3: (3.4477, 10.2589, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.8801, 8.93195e-05, -1.59803e-05, 2.26734e-07, 0.0),
    3: (-26.0761, 0.000801991, -0.000109865, 4.19307e-06, -1.65929e-07),
    4: (0.7079, 0.00019015, -3.87917e-05, 8.76025e-07, -3.24756e-08),
    5: (-0.4742, 0.000450016, 4.48738e-05, -3.79556e-06, 0.0),
    8: (0.814, -0.0011243, 5.37408e-05, -1.01121e-06, 0.0),
    9: (-2.4434, -0.00105938, 4.60167e-05, -8.38383e-07, 0.0),
    12: (0.0, 0.000497477, -3.14535e-05, -3.04078e-08, 0.0),
    14: (0.0, -0.000827827, 5.41341e-05, -6.06561e-07, 0.0),
    15: (0.0, -4.89807e-06, 7.07749e-06, -9.70475e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-59.3919, 1.0, 1.58423),  # 1
        (10.3748, d2, None),
        (14.1522, 3.7, 1.52542),
        (-9.266, d4, None),
        (-7.5095, 1.0, 1.58425),  # 5
        (13.7636, d6, None),
        (20.387, 10.0, 1.52542),
        (-13.4385, 0.4, None),
        (12.4702, 22.0, 1.52542),
        (0.0, 2.0, None),  # 10
        (0.0, 7.9991, None),
        (18.8914, 3.1688, 1.52542),
        (-15.1681, 2.0, None),
        (-13.4956, 12.2, 1.52542),
        (-10.7971, 13.5, None),  # 15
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
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
