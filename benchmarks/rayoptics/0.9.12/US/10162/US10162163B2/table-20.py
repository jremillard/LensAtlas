"""Reproduction lens for a close object, 14 elements, 17.14 mm, magnification 0.7, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.86  # no value depends on it
DISTANCE = 17.3249  # of the object

ASPHERES = {  # surface: K, A4
    7: (0.0, -1.4354e-05),
    10: (-0.973, -4.39795e-05),
    18: (-0.579, -0.000120369),
    19: (0.0, 9.76785e-05),
    20: (0.0, -3.96436e-07),
    21: (0.0, 3.3203e-05),
    22: (-4.0, 3.54179e-05),
    23: (0.0, 2.28057e-05),
    24: (0.0, 0.000139991),
    25: (0.0, 0.000119101),
    26: (0.0, 9.75033e-05),
    27: (0.0, -0.000351511),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-54.261, 3.17, 1.59522),  # 1
    (-18.186, 1.0, None),
    (18.851, 4.02, 1.7552),
    (-91.514, 2.75, None),
    (-25.396, 0.7, 1.6727),  # 5
    (10.785, 4.88, None),
    (53.315, 3.04, 1.691),
    (-54.764, 0.1, None),
    (22.477, 4.41, 1.497),
    (-16.111, 0.1, None),  # 10
    (10.609, 2.67, 1.65412),
    (-439.195, 0.7, 1.72047),
    (7.839, 1.47, None),
    (0.0, 1.02, None),
    (-11.743, 0.7, 1.72047),  # 15
    (8.055, 4.41, 1.618),
    (-15.206, 0.3, None),
    (-38.253, 4.5, 1.497),
    (-13.427, 2.98, None),
    (-48.786, 4.5, 1.497),  # 20
    (-11.803, 1.24, None),
    (27.742, 4.5, 1.7552),
    (-66.985, 0.1, None),
    (25.387, 2.92, 1.53368),
    (9.988, 4.49, None),  # 25
    (-11.541, 0.7, 1.53368),
    (31.354, 0.93, None),
    (0.0, 0.4, 1.5164),
    (0.0, 1.0, None),  # 29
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
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))
