"""Reproduction lens for a close object, 14 elements, 57.11 mm, magnification 0.33, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 30.0365  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -1.92165e-05, 1.09278e-08, 0.0),
    6: (-1.074, 2.02385e-05, 2.59222e-08, 0.0),
    13: (0.0, -1.16004e-06, -2.51732e-08, 0.0),
    14: (0.216, -1.64308e-06, 3.04689e-08, 0.0),
    18: (-8.723, -2.47687e-05, -3.20757e-08, 0.0),
    19: (0.0, -2.25112e-05, -4.19122e-08, 0.0),
    24: (0.0, 2.37416e-05, 0.0, 0.0),
    25: (0.0, 4.15526e-05, 0.0, 0.0),
    26: (0.0, -6.91467e-05, 9.28415e-08, 0.0),
    27: (0.0, -7.1872e-05, 4.49954e-08, 1.5978e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (153.364, 16.01, 1.91082),  # 1
    (-977.024, 23.48, None),
    (259.518, 7.58, 1.91082),
    (-1370.022, 44.07, None),
    (-65.913, 1.0, 1.5836),  # 5
    (23.807, 11.23, None),
    (51.65, 4.9, 1.497),
    (-32.981, 5.65, None),
    (-77.439, 2.63, 1.84666),
    (-26.423, 0.7, 1.72047),  # 10
    (204.574, 0.76, None),
    (0.0, -0.46, None),
    (49.832, 4.22, 1.53366),
    (-24.204, 0.3, None),
    (-25.551, 0.7, 1.72047),  # 15
    (95.296, 3.75, 1.618),
    (-33.299, 0.1, None),
    (68.048, 4.5, 1.497),
    (-67.44, 1.89, None),
    (24.298, 4.5, 1.7859),  # 20
    (38.831, 1.4, None),
    (32.697, 2.01, 1.59551),
    (15.131, 8.33, None),
    (-24.252, 3.77, 1.53366),
    (-30.0, 8.68, None),  # 25
    (-294.255, 5.0, 1.53366),
    (40.862, 3.0, None),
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
