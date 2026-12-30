"""Microscope objective for a close object, 14 elements, 4.88 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it
DISTANCE = 2.3914  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.753, 0.000153644, 3.51095e-05, 3.76371e-07, 0.0),
    2: (-52.983, 0.00119282, -4.36922e-05, 4.49809e-07, 0.0),
    3: (-1.023, -4.33927e-05, 1.26681e-06, 1.6967e-08, 0.0),
    4: (-2.862, 8.9243e-06, 4.4311e-06, -2.90479e-08, 0.0),
    5: (0.0, 0.000182796, -3.80553e-06, -3.13184e-07, 0.0),
    6: (0.0, -0.000174059, -1.12245e-06, -3.34962e-07, 0.0),
    7: (-2.012, 1.52723e-05, -8.41101e-06, 3.66174e-07, 0.0),
    8: (-3.986, 8.69409e-06, 1.21957e-06, 2.32185e-07, 0.0),
    16: (-1.895, 0.000131025, -4.14291e-07, -1.11771e-07, 0.0),
    17: (-0.03, 5.11989e-06, 1.41228e-06, 0.0, 0.0),
    18: (0.0, 3.58772e-05, 3.6879e-06, 0.0, 0.0),
    19: (-0.665, -9.13946e-05, -9.02423e-06, -1.32639e-07, 0.0),
    20: (-0.869, 9.86704e-05, -1.9722e-05, 3.10896e-08, 0.0),
    21: (0.0, 0.00010934, 1.74012e-06, 0.0, 0.0),
    22: (-7.881, 4.76596e-05, 1.36921e-06, -6.41081e-08, -1.9883e-09),
    23: (0.0, -0.000116502, -1.10099e-07, -1.34141e-08, -1.2332e-09),
    24: (-0.003, -0.00269363, 5.72972e-05, -2.11668e-06, -1.7959e-08),
    25: (0.0, -0.000149191, -1.19921e-05, -8.57893e-07, 0.0),
    26: (0.0, -0.000257594, 1.16204e-05, -9.02596e-07, 0.0),
    27: (-68.041, -0.0026593, 7.91869e-05, -3.96242e-06, 4.79066e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.094, 2.25, 1.53368),  # 1
    (-21.978, 0.05, None),
    (14.759, 2.61, 1.84666),
    (-12.484, 1.35, None),
    (-12.647, 0.5, 1.58364),  # 5
    (-300.282, 0.05, None),
    (8.853, 2.98, 1.497),
    (-6.9, 0.75, None),
    (-25.846, 1.61, 1.618),
    (-5.005, 0.7, 1.72047),  # 10
    (8.524, 2.75, None),
    (0.0, 0.24, None),
    (-16.089, 0.7, 1.72047),
    (10.367, 1.58, 1.618),
    (-11.398, 0.05, None),  # 15
    (14.113, 1.91, 1.497),
    (-13.179, 0.05, None),
    (12.193, 2.41, 1.497),
    (-16.975, 0.56, None),
    (-11.963, 0.46, 1.58364),  # 20
    (-1533.737, 1.63, None),
    (14.75, 1.84, 1.6349),
    (-19.85, 4.58, None),
    (-8.763, 0.5, 1.53368),
    (-22.584, 1.25, None),  # 25
    (-5.43, 0.5, 1.53368),
    (17.171, 1.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 1.3, None),  # 29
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))
