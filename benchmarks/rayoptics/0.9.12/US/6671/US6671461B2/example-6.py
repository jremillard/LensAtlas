"""Zoom viewfinder with a picture inside, 7 elements, 0.743 to 2.072 times. RayOptics 0.9.12.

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
    1: (9.1623, 4.9049, 6.619),
    2: (7.1846, 8.2975, 5.2041),
    3: (3.4243, 16.2619, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.295, 5.82582e-06, -2.91852e-07, 1.53866e-09),
    3: (-0.2618, -8.99427e-05, -3.14079e-07, -8.23133e-09),
    4: (-0.0224, 8.74333e-05, -3.77249e-07, -3.31925e-09),
    5: (0.2138, 0.000611164, -3.28266e-05, 7.55363e-07),
    6: (-0.0425, 2.44411e-05, -2.80434e-05, 6.7088e-07),
    8: (0.1564, 0.000236396, -1.54507e-06, 3.28513e-08),
    9: (0.0138, 7.48388e-06, -1.90449e-06, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    15: (0.0, 5.20019e-05, 1.50643e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (81.9112, 1.0, 1.58423),  # 1
        (10.0742, d2, None),
        (10.3535, 4.3238, 1.52542),
        (-20.9984, d4, None),
        (-10.0333, 1.0, 1.58425),  # 5
        (10.3333, d6, None),
        (11.313, 9.9, 1.52542),
        (-23.1581, 0.5, None),
        (15.7417, 22.5485, 1.52542),
        (0.0, 2.2615, None),  # 10
        (0.0, 2.55, None),
        (15.231, 15.56, 1.52542),
        (-39.13, 1.75, None),
        (24.5529, 5.32, 1.497),
        (-15.8669, 17.0491, None),  # 15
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
