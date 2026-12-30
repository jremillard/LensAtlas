"""Miniature camera lens, 4 elements, 1.88 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-13.8482, 0.23283, -1.1727, 7.4559, -50.712, 225.82, -605.1, 939.86, -780.01, 267.19),
    3: (-17.6665, 0.45588, -4.3777, 14.45, -29.451, 15.319, 77.591, -190.35, 175.06, -59.463),
    4: (-13.8654, 0.93285, -5.8615, 28.856, -121.81, 349.5, -663.23, 807.84, -571.86, 177.45),
    5: (-0.1462, 0.2397, -0.80595, 4.4129, -26.405, 73.432, -111.05, 95.883, -44.882, 8.9482),
    6: (-15.3806, 0.019934, -1.2155, 8.1722, -29.215, 57.375, -62.617, 37.025, -10.273, 0.78009),
    7: (7.3531, -2.7853, 13.881, -52.274, 140.78, -260.36, 318.74, -243.82, 104.78, -19.171),
    8: (-4.2905, -0.3497, 2.7239, -14.771, 45.362, -87.73, 108.25, -82.882, 35.965, -6.7961),
    9: (-1.3241, 0.2852, -2.7765, 7.3267, -11.748, 12.02, -7.8191, 3.0937, -0.66945, 0.059245),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.0778, None),  # 1
    (1.5715, 0.2922, 1.53),
    (1.2365, 0.0989, None),
    (1.1294, 0.4031, 1.63),
    (4.0414, 0.2789, None),  # 5
    (-1.7798, 0.4669, 1.53),
    (-11.7739, 0.08, None),
    (0.6075, 0.3285, 1.63),
    (0.9712, 0.3309, None),
    (0.0, 0.25, 1.51),  # 10
    (0.0, 0.4706, None),  # 11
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
