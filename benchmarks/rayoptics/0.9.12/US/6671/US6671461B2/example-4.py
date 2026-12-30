"""Zoom viewfinder with a picture inside, 7 elements, 0.574 to 1.68 times. RayOptics 0.9.12.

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
    1: (21.4497, 1.0, 1.9906),
    2: (10.4751, 7.7777, 3.8269),
    3: (6.4304, 16.8353, 1.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3022, -0.000200833, 3.41784e-06, -1.63261e-08),
    3: (-0.1825, -0.000254261, 5.60513e-07, -3.79136e-09),
    6: (-0.0762, -0.000157743, -3.09431e-06, 4.76542e-08),
    8: (0.1928, 4.63808e-05, -2.97595e-07, 8.60163e-09),
    12: (0.0, -0.000608556, -8.85765e-06, 0.0),
    14: (0.0, 0.000152011, -1.19503e-06, 0.0),
    15: (0.0, 0.000106106, 8.55846e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-27.7265, 0.7033, 1.58423),  # 1
        (12.5528, d2, None),
        (11.361, 3.8444, 1.49241),
        (-15.8341, d4, None),
        (-18.1098, 0.7, 1.58423),  # 5
        (11.6071, d6, None),
        (53.8289, 12.8726, 1.52542),
        (-14.5655, 1.0, None),
        (23.4433, 34.8807, 1.52542),
        (-28.7418, 1.4329, None),  # 10
        (0.0, 6.9526, None),
        (-12.6182, 3.6221, 1.58423),
        (-15.2579, 1.1803, None),
        (24.0716, 8.3376, 1.52542),
        (-11.3348, 15.7651, None),  # 15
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
