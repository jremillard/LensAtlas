"""Wide-angle lens, 6 elements, 1.06 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (2.2512, 0.044515, -0.03037, 0.010179, -0.0015695, -0.00019331, 0.00014343, -2.8822e-05, 2.7186e-06, -1.023e-07),
    4: (-0.84277, 0.099051, 0.0070144, -0.20033, 0.37442, -0.37297, 0.22234, -0.080755, 0.017224, -0.0017485),
    8: (203.6, -0.00013892, -0.13635, 0.7987, -3.5994, 9.9523, -17.75, 19.404, -11.774, 3.0244),
    9: (0.77543, 0.18761, -1.2636, 4.1933, -9.4996, 14.242, -13.886, 8.4608, -2.9228, 0.43633),
    10: (77.404, 0.0028099, -0.87126, 3.2043, -7.6592, 11.87, -11.939, 7.5654, -2.7358, 0.42925),
    11: (-12.589, -0.064347, 0.050131, -0.017737, -0.0698, 0.14094, -0.13127, 0.069377, -0.019915, 0.0024032),
    12: (-8.2225, -0.0020115, 0.015718, -0.014014, 0.007006, -0.0023387, 0.00049148, -5.1961e-05, -1.3787e-06, 1.682e-07),
    13: (0.15834, 0.027276, -0.0088334, 0.012414, -0.0091069, 0.0047886, -0.0016029, 0.00032312, -3.732e-05, 2.0127e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.295, 0.575, 1.73),  # 1
    (2.847, 1.373, None),
    (7.887, 0.749, 1.54),
    (1.098, 1.092, None),
    (12.765, 1.496, 1.96),  # 5
    (-8.112, 0.356, None),
    (0.0, 0.512, None),
    (14.87, 0.974, 1.54),
    (-1.854, 0.03, None),
    (-10.771, 0.435, 1.67),  # 10
    (1.829, 0.152, None),
    (1.681, 1.806, 1.54),
    (-2.218, 0.898, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.0, None),  # 15
    (0.0, 0.4, 1.52),
    (0.0, 0.05, None),  # 17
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
