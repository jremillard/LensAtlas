"""Zoom viewfinder with a picture inside, 8 elements, 0.685 to 2.016 times. RayOptics 0.9.12.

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
    1: (25.8073, 0.9957, 3.5101),
    2: (13.2103, 9.3832, 4.5817),
    3: (8.2556, 20.5408, 1.644),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3018, -0.000108269, 9.30175e-07, -1.42679e-09),
    3: (-0.1791, -0.000131719, 1.67274e-07, -6.28754e-10),
    6: (-0.0761, -0.000110385, -3.75495e-07, 2.90075e-09),
    8: (0.1945, 3.40022e-05, -8.32444e-08, 2.90545e-09),
    12: (0.0, -0.000280853, -6.97108e-06, 0.0),
    16: (0.0, 3.07353e-05, 9.18614e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-31.2936, 1.3442, 1.58423),  # 1
        (16.8814, d2, None),
        (14.1167, 4.152, 1.49241),
        (-20.484, d4, None),
        (-20.2406, 0.9963, 1.58423),  # 5
        (14.9676, d6, None),
        (41.4899, 14.6927, 1.52542),
        (-17.9428, 0.5, None),
        (34.5533, 39.7402, 1.52542),
        (-28.4392, 4.551, None),  # 10
        (0.0, 7.9719, None),
        (-9.6322, 3.1829, 1.58423),
        (-10.6815, 1.6105, None),
        (19.4893, 1.0, 1.58423),
        (13.649, 5.4672, 1.49241),  # 15
        (-12.4053, 15.7651, None),  # 16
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
