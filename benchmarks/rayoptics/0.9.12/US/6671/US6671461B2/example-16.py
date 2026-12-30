"""Zoom viewfinder with a picture inside, 7 elements, 0.429 to 2.024 times. RayOptics 0.9.12.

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
    1: (10.3532, 1.25, 8.8787),
    2: (6.2169, 7.8558, 6.4091),
    3: (1.8288, 17.653, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3022, 1.94109e-05, -1.53742e-06, 9.18621e-09),
    3: (-0.2549, -7.62311e-05, -2.11044e-06, 9.22506e-09),
    4: (-0.0175, 0.000118065, -1.28525e-06, 1.15858e-08),
    5: (0.2594, 0.000773262, -4.07569e-05, 6.35774e-07),
    6: (-0.0434, 2.49683e-05, -3.63701e-05, 8.31505e-07),
    8: (0.1534, 0.000167581, -1.3421e-06, 5.76435e-09),
    9: (0.0177, 9.17386e-06, -1.80151e-06, 0.0),
    12: (0.0, -0.000302442, -2.91068e-06, 0.0),
    15: (0.0, 5.38216e-05, 6.59977e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (244.6491, 1.0, 1.58423),  # 1
        (10.7182, d2, None),
        (9.8239, 4.5281, 1.52542),
        (-19.658, d4, None),
        (-9.4259, 1.0, 1.58425),  # 5
        (9.7259, d6, None),
        (13.6837, 9.9, 1.52542),
        (-17.509, 0.5, None),
        (15.669, 22.4657, 1.52542),
        (0.0, 2.3443, None),  # 10
        (0.0, 4.2463, None),
        (24.2774, 15.9476, 1.52542),
        (-225.2944, 2.0463, None),
        (37.1333, 3.6458, 1.52542),
        (-14.1787, 16.8295, None),  # 15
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
