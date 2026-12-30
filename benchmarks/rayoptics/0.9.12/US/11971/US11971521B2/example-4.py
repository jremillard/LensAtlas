"""Miniature camera lens, 4 elements, 1.79 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-18.901, 0.16515, -2.8107, 24.39, -157.18, 606.25, -1403.8, 1901.3, -1388.0, 423.4),
    3: (-82.2118, 1.2627, -14.353, 79.736, -299.89, 723.73, -1099.7, 1017.6, -522.42, 113.85),
    4: (-37.2199, -0.65812, -0.53763, 9.4286, -36.454, 79.305, -100.26, 72.44, -27.73, 4.3608),
    5: (-4.2255, -0.077158, -0.086768, -2.3077, 17.28, -43.872, 56.516, -40.207, 15.088, -2.3334),
    6: (-93.9814, 1.0596, -2.134, 4.2989, -7.1771, 8.7584, -7.3578, 4.0315, -1.3011, 0.18717),
    7: (-4.4313, -0.17835, -0.43507, 5.1302, -17.392, 34.367, -41.753, 30.527, -12.352, 2.1292),
    8: (-1.9079, 0.20745, 0.12863, -3.9316, 15.041, -31.115, 37.692, -26.559, 10.046, -1.5718),
    9: (-10.4363, 0.74256, -1.5947, 3.3004, -6.3527, 8.04, -6.1614, 2.7582, -0.66056, 0.06488),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0553, None),  # 1
    (1.71, 0.335, 1.53),
    (1.53, 0.1693, None),
    (-5.6, 0.4779, 1.63),
    (-0.7676, 0.03, None),  # 5
    (-9.9995, 0.607, 1.53),
    (1.4401, 0.2823, None),
    (1.3024, 0.33, 1.63),
    (2.6999, 0.4249, None),
    (0.0, 0.25, 1.51),  # 10
    (0.0, 0.2329, None),  # 11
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
