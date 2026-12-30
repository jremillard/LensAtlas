"""Zoom viewfinder with a picture inside, 7 elements, 0.533 to 2.05 times. RayOptics 0.9.12.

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
    1: (11.754, 1.25, 7.6424),
    2: (7.4253, 8.1247, 5.0964),
    3: (3.7541, 15.8923, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2951, -9.8547e-06, -3.31289e-07, 3.0006e-09),
    3: (-0.2607, -9.27092e-05, -8.01222e-07, 2.80942e-09),
    4: (-0.0224, 0.0001023, -7.73167e-07, 5.82839e-09),
    5: (0.2137, 0.000586855, -2.95943e-05, 6.45936e-07),
    6: (-0.0425, -2.30372e-05, -2.55725e-05, 6.22366e-07),
    8: (0.1564, 0.000156106, -7.63871e-08, 4.09536e-09),
    9: (0.0137, 9.52536e-07, -1.05084e-06, 0.0),
    12: (0.0, -0.0012345, 1e-05, 0.0),
    15: (0.0, 3.90391e-05, 1.54761e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (166.7316, 1.0, 1.58423),  # 1
        (10.3218, d2, None),
        (10.2841, 4.3636, 1.52542),
        (-19.9166, d4, None),
        (-9.8214, 1.0, 1.58425),  # 5
        (10.1214, d6, None),
        (13.2873, 9.9, 1.52542),
        (-17.5762, 0.5, None),
        (15.4406, 22.6932, 1.52542),
        (0.0, 2.1168, None),  # 10
        (0.0, 2.4325, None),
        (28.5591, 14.7924, 1.52542),
        (-24.5754, 1.262, None),
        (27.5003, 4.1395, 1.52542),
        (-16.2956, 16.6524, None),  # 15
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
