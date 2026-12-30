"""Zoom viewfinder with a picture inside, 7 elements, 0.528 to 2.073 times. RayOptics 0.9.12.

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
    1: (11.7539, 1.25, 8.1857),
    2: (7.0573, 8.5614, 5.3729),
    3: (3.4654, 16.1337, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2947, 2.38204e-05, 4.876e-07, -3.73584e-09),
    3: (-0.262, -0.000135699, 4.65011e-07, -1.87327e-08),
    4: (-0.0225, 4.04582e-05, 7.12976e-08, -9.7645e-09),
    5: (0.2139, 0.000619005, -3.14679e-05, 7.58697e-07),
    6: (-0.0424, 4.58626e-05, -2.40512e-05, 5.34729e-07),
    8: (0.1566, 0.000205649, 2.93949e-07, 2.68796e-08),
    9: (0.0143, 7.12313e-06, -6.74794e-07, 0.0),
    12: (0.0, -0.00115138, 8.42829e-06, 0.0),
    15: (0.0, 4.5611e-05, 1.18793e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (38.8071, 1.0, 1.58423),  # 1
        (8.9754, d2, None),
        (9.9087, 4.3628, 1.52542),
        (-23.7155, d4, None),
        (-10.0428, 1.0, 1.58425),  # 5
        (10.3428, d6, None),
        (11.5157, 9.9, 1.52542),
        (-22.7435, 0.5, None),
        (15.437, 22.2718, 1.52542),
        (0.0, 2.1155, None),  # 10
        (0.0, 2.3895, None),
        (18.2155, 15.5672, 1.52542),
        (-36.4337, 1.8054, None),
        (26.166, 4.9762, 1.52542),
        (-16.4971, 16.9055, None),  # 15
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
