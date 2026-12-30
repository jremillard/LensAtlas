"""Microscope objective for a close object, 9 elements, 10.21 mm, magnification 1.05, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.51  # no value depends on it
DISTANCE = 19.7815  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 5.71106e-05, 0.0),
    12: (-0.579, 1.53768e-05, 0.0),
    13: (0.0, 6.02131e-05, 0.0),
    14: (0.0, -8.63826e-05, 0.0),
    15: (0.0, -5.74333e-05, 0.0),
    16: (0.0, 0.000182606, 0.0),
    17: (0.0, -0.000451042, -1.53697e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.001, 3.55, 1.497),  # 1
    (-20.144, 0.1, None),
    (14.839, 2.95, 1.497),
    (-204.753, 1.38, None),
    (9.541, 3.61, 1.618),  # 5
    (-22.503, 0.94, 1.72047),
    (5.977, 1.25, None),
    (0.0, 1.09, None),
    (-7.57, 1.76, 1.90366),
    (-16.099, 2.78, 1.618),  # 10
    (-10.217, 0.1, None),
    (11.695, 5.99, 1.497),
    (-15.54, 1.31, None),
    (26.431, 2.57, 1.58364),
    (405.879, 5.84, None),  # 15
    (-6.493, 0.7, 1.53368),
    (676.071, 3.7, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.31, None),  # 19
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
print(json.dumps(out))
