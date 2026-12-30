"""Microscope objective for a close object, 9 elements, 9.34 mm, magnification 1.04, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.47  # no value depends on it
DISTANCE = 25.0051  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 7.06954e-05, 0.0),
    12: (-0.579, 3.23636e-08, 0.0),
    13: (0.0, 1.99801e-05, 0.0),
    14: (0.0, -0.000542705, 0.0),
    15: (0.0, -1.29917e-05, 0.0),
    16: (0.0, 0.000443608, 0.0),
    17: (0.0, -0.000774339, -4.96705e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 3.16, 1.497),  # 1
    (-29.914, 1.23, None),
    (12.304, 3.27, 1.497),
    (133.906, 0.19, None),
    (9.781, 3.54, 1.618),  # 5
    (-30.296, 0.98, 1.72047),
    (6.12, 1.14, None),
    (0.0, 0.73, None),
    (-13.763, 0.7, 1.90366),
    (-552.475, 1.65, 1.618),  # 10
    (-30.0, 0.1, None),
    (7.964, 2.99, 1.497),
    (29.995, 1.94, None),
    (105.854, 2.67, 1.58364),
    (-9.793, 5.72, None),  # 15
    (-5.613, 0.7, 1.53368),
    (4970.723, 3.7, None),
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
