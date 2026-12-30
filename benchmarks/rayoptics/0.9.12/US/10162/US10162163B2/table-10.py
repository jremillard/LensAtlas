"""Reproduction lens for a close object, 15 elements, 36.39 mm, magnification 0.4, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 22.0163  # of the object

ASPHERES = {  # surface: K, A4, A6
    7: (-1.0, -3.70912e-05, 1.59394e-07),
    8: (-0.553, -2.1794e-06, 0.0),
    15: (0.0, 1.98953e-06, 0.0),
    16: (6.562, 4.04195e-05, 0.0),
    22: (0.0, 8.15542e-06, 0.0),
    23: (0.0, 5.13863e-05, 0.0),
    26: (0.0, -0.000194239, 0.0),
    27: (0.0, -1.89042e-05, 0.0),
    28: (0.0, 8.97798e-05, 0.0),
    29: (0.0, -0.000209862, 1.99502e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1000.0, 12.02, 1.744),  # 1
    (-75.5, 15.36, None),
    (150.0, 6.54, 1.744),
    (-120.513, 13.67, None),
    (29.997, 3.4, 1.65844),  # 5
    (21.508, 7.64, None),
    (-16.766, 1.51, 1.68893),
    (23.675, 4.33, None),
    (78.561, 4.88, 1.497),
    (-17.774, 0.31, None),  # 10
    (144.084, 4.14, 1.84666),
    (-20.335, 2.18, 1.72047),
    (48.592, 1.09, None),
    (0.0, -0.54, None),
    (22.36, 4.08, 1.53366),  # 15
    (-51.095, 0.3, None),
    (-91.654, 1.5, 1.72047),
    (16.117, 5.91, 1.618),
    (-27.784, 0.1, None),
    (0.0, 21.0, 1.84666),  # 20
    (0.0, 0.1, None),
    (22.867, 5.99, 1.497),
    (-29.539, 0.3, None),
    (39.218, 2.45, 1.70154),
    (12.794, 5.51, None),  # 25
    (-100.547, 4.5, 1.53366),
    (-15.0, 1.73, None),
    (-13.523, 1.0, 1.53366),
    (34.257, 3.0, None),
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
