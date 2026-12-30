"""Miniature camera lens, 5 elements, 3.63 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.109485, 0.0196309, -0.1965316, 0.8445733, -1.958527, 2.045365, 0.2469822, -2.81817, 2.554451, -0.7714514),
    3: (0.5159893, -0.3478435, -1.585724, 14.95298, -55.98312, 124.3143, -174.0764, 150.463, -73.24215, 15.33838),
    4: (0.433687, -0.3932523, -2.014276, 19.7235, -75.80828, 173.8658, -252.6192, 227.6889, -115.988, 25.47475),
    5: (-0.7250467, 0.1597878, -4.941724, 43.67168, -211.0428, 638.2435, -1227.197, 1456.25, -971.6176, 278.9419),
    6: (-1.0, 0.01712448, -2.796328, 19.81596, -85.96558, 234.5025, -404.7148, 428.7236, -254.8004, 65.47661),
    7: (-1.0, -0.1395394, 0.1574205, -1.78154, 6.682577, -14.25418, 18.42587, -14.3434, 6.219672, -1.142116),
    8: (0.0, 0.07600523, -0.3141305, 0.4714353, -0.8855708, 1.521222, -1.851934, 1.376567, -0.5480955, 0.0892),
    9: (-2.466285, 0.0712629, -0.2638511, 0.3940781, -0.3913931, 0.2656622, -0.090188, 0.001554599, 0.00679358, -0.00121142),
    10: (21.71846, -0.3359768, 0.1605923, 0.01777543, -0.05011791, 0.02644113, -0.00785643, 0.0014099, -0.000140978, 5.99244e-06),
    11: (-5.799982, -0.2172774, 0.1843677, -0.1200356, 0.05542673, -0.01752291, 0.00361759, -0.0004569088, 3.138665e-05, -8.704106e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3598, None),  # 1
    (1.3819, 0.621, 1.544),
    (3.1957, 0.0403, None),
    (2.8925, 0.21, 1.671),
    (2.4609, 0.3636, None),  # 5
    (0.0, 0.3834, 1.535),
    (0.0, 0.3582, None),
    (-5.0815, 0.5524, 1.544),
    (-1.2094, 0.215, None),
    (14.3437, 0.4553, 1.535),  # 10
    (1.143, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.4996, None),  # 13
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
