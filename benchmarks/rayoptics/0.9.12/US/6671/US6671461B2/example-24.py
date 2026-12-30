"""Zoom viewfinder with a picture inside, 7 elements, 0.457 to 1.602 times. RayOptics 0.9.12.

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
    1: (11.4348, 1.25, 8.1779),
    2: (8.0329, 6.8862, 5.9436),
    3: (4.3575, 14.8224, 1.6828),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2958, 3.44925e-06, 4.20426e-07, -7.66223e-09),
    3: (-0.2616, -0.000270426, 1.77644e-06, -2.00847e-07),
    4: (-0.0223, -7.38297e-05, 6.70806e-07, -1.54652e-07),
    5: (0.2135, 0.000349998, -1.71207e-05, 3.68862e-07),
    6: (-0.043, -0.000178394, -7.98576e-06, 1.76981e-07),
    8: (0.1579, 4.99038e-06, 8.82927e-07, 1.18585e-08),
    9: (0.012, -0.00012873, 5.21275e-07, 0.0),
    12: (0.0, -0.000249634, 1.72455e-07, 2.31794e-09),
    14: (0.0, 8.06332e-06, 4.07603e-07, -1.41628e-08),
    15: (0.0, 3.96776e-05, 5.11111e-08, -1.38979e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (75.2465, 1.0, 1.58423),  # 1
        (8.8816, d2, None),
        (10.2728, 4.1473, 1.52542),
        (-18.0037, d4, None),
        (-10.0864, 1.0, 1.58425),  # 5
        (10.3864, d6, None),
        (19.6921, 4.3014, 1.52542),
        (-13.1461, 0.5, None),
        (21.4624, 27.5577, 1.52542),
        (0.0, 2.133, None),  # 10
        (0.0, 8.3794, None),
        (18.8914, 3.1249, 1.52542),
        (-18.8429, 2.5, None),
        (-19.8984, 14.0, 1.52542),
        (-12.6982, 16.9541, None),  # 15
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
