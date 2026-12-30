"""Zoom viewfinder with a picture inside, 7 elements, 0.743 to 2.07 times. RayOptics 0.9.12.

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
    1: (9.1683, 4.8993, 6.6171),
    2: (7.1925, 8.2891, 5.2031),
    3: (3.4339, 16.2507, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2949, 6.66017e-06, -2.62591e-07, 1.12121e-09),
    3: (-0.2625, -7.9719e-05, -6.29748e-07, -1.17464e-09),
    4: (-0.0226, 9.61346e-05, -6.24988e-07, -2.63996e-09),
    5: (0.2132, 0.000622361, -3.35122e-05, 7.43683e-07),
    6: (-0.0427, 3.84712e-05, -2.913e-05, 6.92795e-07),
    8: (0.1561, 0.000224263, -1.03011e-06, 3.32247e-08),
    9: (0.0135, -5.19982e-06, -1.46612e-06, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    15: (0.0, 7.35154e-05, 2.26014e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (81.9602, 1.0, 1.58423),  # 1
        (10.0611, d2, None),
        (10.3753, 4.3253, 1.52542),
        (-20.8601, d4, None),
        (-10.0315, 1.0, 1.58425),  # 5
        (10.3315, d6, None),
        (11.2984, 9.9, 1.52542),
        (-23.0708, 0.5, None),
        (15.8095, 22.553, 1.52542),
        (0.0, 2.257, None),  # 10
        (0.0, 2.55, None),
        (15.4188, 15.56, 1.52542),
        (-37.3902, 1.75, None),
        (20.4078, 5.32, 1.43389),
        (-14.4726, 17.0491, None),  # 15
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
