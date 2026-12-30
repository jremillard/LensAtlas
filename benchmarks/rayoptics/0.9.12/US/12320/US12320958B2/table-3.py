"""Miniature camera lens, 6 elements, 3.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (0.0949, -0.048199, 1.4782, -16.408, 104.73, -408.6, 1012.0, -1575.6, 1434.1, -592.01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (2.8895, -0.096721, -0.68609, 10.279, -101.31, 621.13, -2369.4, 5511.8, -7175.2, 3994.1, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (4.9807, -0.13688, -0.33726, 5.4696, -68.712, 519.26, -2234.7, 5536.5, -7426.3, 4174.7, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-89.186, 0.080279, -0.90795, -1.6574, 37.494, -149.6, 291.67, -319.64, 209.94, -77.188, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-9.5733, -0.058123, -0.64206, -3.4263, 41.837, -181.09, 459.81, -778.72, 848.35, -436.35, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-36.1116, 0.038046, -0.29807, 1.3779, -10.822, 49.42, -126.52, 181.11, -133.7, 38.804, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (90.0, -0.19974, 1.2691, -15.126, 125.43, -702.41, 2704.2, -7234.7, 13401.0, -16814.0, 13584.0, -6345.1, 1293.1, 0.0, 0.0),
    9: (1.5358, -0.16946, -0.97401, 13.643, -104.55, 507.42, -1644.9, 3647.3, -5552.6, 5708.9, -3788.3, 1464.5, -250.47, 0.0, 0.0),
    10: (65.3777, -0.36014, 1.2418, -9.1161, 45.893, -165.48, 434.06, -833.92, 1177.1, -1215.6, 905.66, -472.92, 163.98, -33.865, 3.1487),
    11: (0.6997, -0.46824, 1.6238, -5.9045, 15.807, -30.292, 42.128, -42.733, 31.764, -17.34, 6.9113, -1.9701, 0.3829, -0.045673, 0.0025286),
    12: (-10.7439, -0.81435, 0.93376, -0.71302, 0.45008, -0.25103, 0.1183, -0.043598, 0.011957, -0.0023794, 0.0003368, -3.295e-05, 2.1142e-06, -7.9951e-08, 1.3491e-09),
    13: (-4.097, -0.42809, 0.56624, -0.52524, 0.35308, -0.17304, 0.061735, -0.015955, 0.0029508, -0.00038077, 3.2528e-05, -1.6216e-06, 2.7521e-08, 1.2214e-09, -5.1126e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1725, None),  # 1
    (1.3293, 0.337, 1.54),
    (2.6369, 0.1216, None),
    (113.7177, 0.1717, 1.67),
    (-21.9799, 0.008, None),  # 5
    (4.6406, 0.21, 1.67),
    (2.7016, 0.1932, None),
    (-30.1468, 0.4598, 1.54),
    (-2.9576, 0.469, None),
    (-12.4917, 0.3713, 1.6),  # 10
    (-3.4305, 0.3769, None),
    (1.2409, 0.3298, 1.53),
    (0.6755, 0.383, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4245, None),  # 15
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
