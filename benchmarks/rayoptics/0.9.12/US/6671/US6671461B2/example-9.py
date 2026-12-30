"""Zoom viewfinder with a picture inside, 8 elements, 0.745 to 2.078 times. RayOptics 0.9.12.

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
    1: (9.1868, 4.8856, 6.6129),
    2: (7.2088, 8.2783, 5.1982),
    3: (3.4518, 16.2383, 0.9952),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2945, 9.89743e-06, -4.30715e-07, 2.58833e-09),
    3: (-0.2627, -6.6921e-05, -9.19006e-07, 6.64337e-10),
    4: (-0.0228, 0.000106273, -8.28362e-07, 3.85729e-09),
    5: (0.2133, 0.000606366, -2.97302e-05, 5.98935e-07),
    6: (-0.0427, 4.82034e-05, -2.89969e-05, 6.72146e-07),
    8: (0.156, 0.000250445, -1.47471e-06, 4.11057e-08),
    9: (0.0136, 5.39717e-06, -1.68771e-06, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    16: (0.0, 3.44659e-05, 1.08095e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (83.1968, 1.0, 1.58423),  # 1
        (10.0574, d2, None),
        (10.4051, 4.3247, 1.52542),
        (-20.6708, d4, None),
        (-10.0283, 1.0, 1.58425),  # 5
        (10.3283, d6, None),
        (11.0837, 9.9, 1.52542),
        (-23.2992, 0.5, None),
        (16.1348, 22.5851, 1.52542),
        (0.0, 2.2249, None),  # 10
        (0.0, 2.55, None),
        (15.1194, 15.56, 1.52542),
        (-32.9857, 1.75, None),
        (22.3114, 1.0, 1.58423),
        (13.0456, 5.4129, 1.52542),  # 15
        (-18.6581, 17.0491, None),  # 16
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
