"""Wide-angle lens, 5 elements, 2.18 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.346, 0.0206, -0.0032645, -2.4002e-05, 0.00022012, -3.7549e-05, 2.3479e-06, 0.0),
    2: (-17.959, 0.031681, -0.017428, 0.010946, -0.0047926, 0.0013734, -0.00015814, 0.0),
    3: (-8.2402, 0.089406, -0.50114, 0.93591, -0.27594, -1.7836, 1.8773, 0.0),
    4: (-14.997, -0.19049, 0.097634, -0.97587, 3.0646, 0.22421, -3.1281e-08, 0.0),
    6: (-20.0, -0.32539, 0.36611, -3.7937, 7.5413, 9.1497, -24.867, 0.0),
    7: (-5.3181, -0.66446, 0.82444, -0.96831, 0.59231, -0.28682, -0.15308, 0.0),
    8: (-2.9058, -0.59685, 1.7556, -2.1898, 1.4623, -0.44871, 0.02325, 0.0),
    9: (-0.68022, -0.15012, 0.67091, -0.61093, 0.31131, -0.088501, 0.010428, 0.0),
    10: (-5.9278, -0.014092, -0.043548, 0.030215, -0.012058, 0.0028174, -0.00032891, 1.4517e-05),
    11: (-0.48272, -0.07636, -0.024091, 0.023179, -0.0091572, 0.0019273, -0.00021646, 9.9903e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.945, 0.668, 1.535),  # 1
    (-2.203, 0.334, None),
    (-3.476, 0.452, 1.535),
    (-3.394, -0.03, None),
    (0.0, 0.134, None),  # 5
    (-25.435, 1.029, 1.542),
    (-0.945, 0.473, None),
    (-0.479, 0.354, 1.64),
    (-1.29, 0.125, None),
    (0.807, 0.765, 1.544),  # 10
    (1.758, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.355, None),  # 13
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
