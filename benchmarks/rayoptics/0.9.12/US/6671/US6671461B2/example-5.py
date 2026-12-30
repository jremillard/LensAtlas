"""Zoom viewfinder with a picture inside, 7 elements, 0.873 to 2.418 times. RayOptics 0.9.12.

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
    1: (29.0804, 1.0, 3.1755),
    2: (15.759, 8.0891, 8.1368),
    3: (8.2552, 22.1773, 2.011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3021, -3.80325e-05, 5.97449e-07, -2.67271e-09),
    3: (-0.1774, -7.61365e-05, 1.22273e-07, -3.41547e-10),
    6: (-0.0759, -3.60399e-05, -1.18573e-07, 9.28811e-10),
    8: (0.19, 1.33964e-05, 5.39206e-08, -9.03386e-11),
    12: (0.0, -0.00026923, -2.03083e-06, 0.0),
    14: (0.0, 8.14903e-05, -1.34641e-06, 0.0),
    15: (0.0, 0.000181061, -6.24901e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-39.3543, 2.0, 1.58423),  # 1
        (20.1886, d2, None),
        (17.8228, 4.555, 1.49241),
        (-20.6969, d4, None),
        (-26.5948, 0.9712, 1.58423),  # 5
        (21.3842, d6, None),
        (49.7469, 16.0933, 1.52542),
        (-23.8038, 0.6446, None),
        (38.3198, 43.7612, 1.52542),
        (-63.9202, 2.7501, None),  # 10
        (0.0, 7.1509, None),
        (-7.981, 3.6432, 1.58423),
        (-11.3215, 1.2765, None),
        (16.6904, 7.6344, 1.52542),
        (-13.221, 15.7651, None),  # 15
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
