"""Infrared lens, 4 elements, 1.81 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-2.1775, 1.8666, -10.941, 65.651, -168.9, 0.0, 0.0, 0.0),
    3: (0.24745, 1.9132, 2.5737, -14.153, 46.668, 0.0, 0.0, 0.0),
    4: (-21.885, 0.51965, -3.4174, 12.647, -31.192, 29.29, 0.0, 0.0),
    5: (-28.059, -1.0459, 1.2095, -4.105, 7.7627, -7.8168, 0.75984, 0.0),
    6: (-0.65887, -0.49772, -0.037584, 1.1644, -12.425, 29.713, -20.779, 0.0),
    7: (-0.696, 0.34437, -0.4603, -1.4706, 1.8243, 2.3583, -2.9939, 0.0),
    8: (-1.6472, -0.2643, 4.2745, -25.923, 68.189, -83.066, 38.507, 0.0),
    9: (-1.3038, 0.54982, 0.87275, -4.6129, 8.2569, -7.0119, 2.5548, -0.20006),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.086, None),  # 1
    (-0.594, 0.162, 1.536),
    (-0.679, 0.01, None),
    (1.068, 0.386, 1.535),
    (1.395, 0.252, None),  # 5
    (1.515, 0.709, 1.507),
    (-0.865, 0.381, None),
    (-0.335, 0.401, 1.641),
    (-0.543, 0.2, None),
    (0.0, 0.145, 1.508),  # 10
    (0.0, 0.353, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
