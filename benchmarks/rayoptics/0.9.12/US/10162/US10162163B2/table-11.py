"""Reproduction lens for a close object, 15 elements, 40.83 mm, magnification 0.33, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 30.0328  # of the object

ASPHERES = {  # surface: K, A4, A6
    7: (-1.0, -3.03636e-05, 2.24632e-07),
    8: (-6.356, 3.47543e-05, 0.0),
    15: (0.0, -5.567e-06, 0.0),
    16: (0.794, 3.35442e-05, 0.0),
    22: (0.0, 6.04102e-06, 0.0),
    23: (0.0, 6.35238e-05, 0.0),
    26: (0.0, -0.000176668, 0.0),
    27: (0.0, 4.88289e-05, 0.0),
    28: (0.0, 0.000183935, 0.0),
    29: (0.0, -0.000264475, -3.11887e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1300.0, 7.57, 1.744),  # 1
    (-92.94, 8.95, None),
    (450.433, 6.9, 1.744),
    (-100.0, 29.57, None),
    (30.062, 1.5, 1.65844),  # 5
    (19.983, 4.85, None),
    (-17.168, 1.54, 1.68893),
    (29.12, 3.97, None),
    (138.714, 4.77, 1.497),
    (-17.755, 0.3, None),  # 10
    (688.712, 4.3, 1.84666),
    (-18.404, 1.65, 1.72047),
    (49.667, 1.16, None),
    (0.0, -0.88, None),
    (20.588, 4.47, 1.53366),  # 15
    (-51.733, 0.3, None),
    (-130.239, 1.5, 1.72047),
    (17.267, 6.23, 1.618),
    (-27.784, 0.1, None),
    (0.0, 21.0, 1.84666),  # 20
    (0.0, 0.1, None),
    (18.93, 6.15, 1.497),
    (-30.795, 0.3, None),
    (37.509, 2.51, 1.70154),
    (10.194, 4.61, None),  # 25
    (65.474, 4.47, 1.53366),
    (-15.0, 1.61, None),
    (-14.191, 1.5, 1.53366),
    (26.505, 3.0, None),
    (0.0, 0.3, 1.51633),  # 30
    (0.0, 0.7, None),  # 31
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
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
radius, thickness, index = ROWS[27]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[28][0], 0.0, None)], first=28))
print(json.dumps(out))
