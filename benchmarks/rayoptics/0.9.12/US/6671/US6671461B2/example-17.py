"""Zoom viewfinder with a picture inside, 7 elements, 0.427 to 2.149 times. RayOptics 0.9.12.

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
    1: (10.0156, 1.25, 9.1244),
    2: (5.987, 7.6739, 6.7292),
    3: (1.4776, 17.9124, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3025, -3.21798e-05, -7.78889e-07, 5.08606e-09),
    3: (-0.2547, -0.000133313, -1.48099e-06, 7.55992e-09),
    4: (-0.0172, 0.000111743, -9.24392e-07, 9.33552e-09),
    5: (0.2714, 0.00127697, -8.18736e-05, 1.94631e-06),
    6: (-0.0432, 0.000365213, -6.62961e-05, 1.63076e-06),
    8: (0.1534, 0.000131305, -7.77237e-07, 1.72405e-08),
    9: (0.0176, -4.3411e-05, -9.40302e-07, 0.0),
    12: (0.0, -0.000247396, -3.97394e-06, 0.0),
    15: (0.0, 5.72418e-05, 3.57168e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-713.7698, 1.0, 1.58423),  # 1
        (11.0797, d2, None),
        (9.7135, 4.62, 1.52542),
        (-18.4096, d4, None),
        (-9.1335, 1.0, 1.58425),  # 5
        (9.4327, d6, None),
        (13.0353, 9.9, 1.52542),
        (-18.2574, 0.5, None),
        (15.8017, 22.4291, 1.52542),
        (0.0, 2.3809, None),  # 10
        (0.0, 4.1914, None),
        (23.7178, 15.9419, 1.52542),
        (-188.7242, 2.0225, None),
        (38.0414, 3.6351, 1.52542),
        (-14.0922, 16.8589, None),  # 15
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
