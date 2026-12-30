"""Zoom viewfinder, angular magnification 0.38 to 1.81. RayOptics 0.9.12.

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
    1: (0.15, 2.3818, 10.9983),
    2: (4.3564, 1.5422, 7.6315),
    3: (6.2304, 7.1497, 0.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.3164, 9.0709e-05, 1.1923e-06, -9.6583e-08, 1.654e-09),
    4: (-1.5733, -0.00064161, -0.00011889, 1.6807e-05, -7.9022e-07),
    5: (0.2689, 0.000634, -0.00036063, 5.9007e-05, -2.9721e-06),
    7: (-0.3158, 7.9692e-05, 2.9273e-05, 7.935e-08, -3.3333e-09),
    8: (-1.0279, 0.00083306, 2.9815e-05, 0.0, 0.0),
    14: (1.5557, -0.0001908, 9.3853e-06, -5.3593e-07, 8.4903e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (16.2219, 2.0494, 1.52542),  # 1
        (-16.3577, d2, None),
        (-27.5035, 0.8, 1.58423),
        (8.8491, d4, None),
        (-6.1117, 0.8, 1.49235),  # 5
        (169.3019, d6, None),
        (7.6182, 3.0, 1.52542),
        (-13.7657, 0.3, None),
        (0.0, 19.8375, 1.52542),
        (0.0, 3.0655, None),  # 10
        (0.0, 0.0, None),
        (15.2764, 29.35, 1.52542),
        (0.0, 1.2, None),
        (15.2205, 2.1, 1.49235),
        (-32.0, 16.5, None),  # 15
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
out["fe"] = focal_length(build(table[8:15], first=9))
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
