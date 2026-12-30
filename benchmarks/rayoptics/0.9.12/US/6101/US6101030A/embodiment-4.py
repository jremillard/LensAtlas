"""Zoom viewfinder with real image, 0.36 to 0.98 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (8.27539, 5.44463, 1.19999),
    2: (2.4455, 5.77575, 6.69877),
    3: (0.91166, 0.92008, 13.08826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00090703, -4.1935e-06, 1.8828e-06, -3.7521e-08),
    3: (0.0, -0.00067595, 7.1527e-06, 1.5114e-07, -9.4091e-09),
    5: (0.0, -0.00084632, 3.1577e-05, -1.95e-06, -1.5774e-08),
    6: (0.0, -0.00027925, 1.2809e-05, -1.2386e-06, 0.0),
    12: (0.0, -0.00018598, 3.6333e-06, -1.5762e-07, 2.6191e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-11.9588, 1.0, 1.58423),  # 1
        (11.2246, d2, None),
        (8.921, 2.7853, 1.49241),
        (64.3493, d4, None),
        (17.2303, 3.504, 1.49241),  # 5
        (-9.8299, d6, None),
        (0.0, 13.75, 1.52542),
        (0.0, 3.4668, None),
        (0.0, 1.0, None),
        (10.7359, 29.5, 1.52542),  # 10
        (0.0, 1.0862, None),
        (10.602, 2.1, 1.49241),
        (1271.8124, 16.5, None),
        (0.0, 0.0, None),  # 14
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
out["f_2"] = focal_length(build(table[2:4], first=3))
out["f_3"] = focal_length(build(table[4:6], first=5))
out["f_123W"] = focal_length(build(table[0:6], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
