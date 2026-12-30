"""Reproduction lens for a close object, 14 elements, 44.93 mm, magnification 0.35, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 59.9171  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 1.28943e-05, -1.34791e-08, 0.0),
    6: (0.0, 2.19446e-05, 4.90652e-09, 0.0),
    13: (0.0, -1.04019e-05, 4.75397e-09, 0.0),
    14: (-0.578, 4.09529e-06, -3.74743e-09, 0.0),
    18: (-5.841, 3.85564e-06, 1.35308e-09, 0.0),
    19: (0.0, -5.49975e-06, 9.32029e-09, 0.0),
    24: (0.0, -6.28772e-06, 0.0, 0.0),
    25: (0.0, 7.74267e-06, 0.0, 0.0),
    26: (0.304, 1.88714e-05, 8.00602e-09, 0.0),
    27: (0.0, -2.1958e-05, 9.18849e-09, -5.39544e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5221.748, 16.37, 1.73077),  # 1
    (-175.401, 1.76, None),
    (-233855.651, 13.32, 1.62041),
    (-154.905, 60.7, None),
    (-28.919, 1.71, 1.5836),  # 5
    (107.81, 7.7, None),
    (59.011, 5.45, 1.497),
    (-46.139, 0.49, None),
    (-5647.022, 4.32, 1.84666),
    (-34.878, 1.5, 1.72047),  # 10
    (57.168, 2.71, None),
    (0.0, 0.37, None),
    (35.185, 6.57, 1.53366),
    (-27.032, 0.1, None),
    (-34.971, 1.53, 1.72047),  # 15
    (39.286, 5.51, 1.618),
    (-98.149, 0.1, None),
    (73.902, 5.84, 1.497),
    (-59.493, 0.61, None),
    (26.168, 5.7, 1.72),  # 20
    (79.838, 1.2, None),
    (90.083, 1.67, 1.58313),
    (17.384, 11.71, None),
    (-473.682, 3.37, 1.53366),
    (-62.504, 11.18, None),  # 25
    (-25.843, 5.0, 1.53366),
    (99.885, 2.51, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.7, None),  # 29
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
