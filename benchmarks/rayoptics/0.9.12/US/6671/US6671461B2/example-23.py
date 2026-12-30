"""Zoom viewfinder with a picture inside, 7 elements, 0.574 to 1.568 times. RayOptics 0.9.12.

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
    1: (8.4479, 2.3409, 10.0702),
    2: (5.938, 8.3613, 6.5597),
    3: (3.5969, 16.2888, 0.9733),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2958, -0.000137883, 3.49813e-06, -2.85996e-08),
    3: (-0.261, -0.000284178, 2.18425e-06, 1.89724e-08),
    4: (-0.0222, -3.94404e-05, 2.36146e-06, 1.07129e-08),
    5: (0.2136, 0.000749839, -3.41182e-05, 9.01815e-07),
    6: (-0.0419, 0.00063392, -3.96052e-05, 1.13002e-06),
    8: (0.1567, 0.000102994, 3.46598e-06, 6.3127e-09),
    9: (0.0129, -6.13561e-05, 1.96098e-06, 0.0),
    12: (0.0, -0.000114754, 2.96268e-06, -4.33585e-08),
    14: (0.0, -0.00014435, -3.21946e-06, 6.14512e-08),
    15: (0.0, -7.32422e-06, 5.88495e-07, -9.0915e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-920.9537, 1.0, 1.58423),  # 1
        (9.933, d2, None),
        (9.6882, 4.151, 1.52542),
        (-23.0106, d4, None),
        (-14.4812, 1.0, 1.58425),  # 5
        (14.7812, d6, None),
        (11.6881, 10.4, 1.52542),
        (-44.1162, 0.5, None),
        (19.0394, 21.0918, 1.52542),
        (0.0, 2.9577, None),  # 10
        (0.0, 8.6051, None),
        (18.8914, 3.0466, 1.52542),
        (-19.3762, 2.5, None),
        (-22.1615, 14.0, 1.52542),
        (-13.133, 16.9541, None),  # 15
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
