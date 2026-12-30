"""Wide-angle lens, 6 elements, 1.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (99.99, 0.0015669, -7.1605e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.96, 0.015461, -0.0067337, 0.00037756, -0.00021638, 0.00014003, 3.7021e-05, -1.2399e-05),
    3: (-0.7393, 0.034946, -0.023179, 0.0026936, 0.0, 0.0, 0.0, 0.0),
    4: (-0.0833, 0.09737, -0.066705, 0.26421, -0.56865, 0.75517, -0.53454, 0.16076),
    6: (26.1965, 0.036796, -0.36799, 1.869, -5.2531, 8.3818, -7.0904, 2.4715),
    7: (1.3029, -0.059527, 0.05277, -0.044458, 0.018599, 0.0055036, -0.008465, 0.0023913),
    8: (-7.4333, -0.033142, 0.026736, -0.013044, 0.0039835, -0.00052018, -2.6957e-05, 9.3045e-06),
    9: (-22.7501, 0.010462, -0.041849, 0.038705, -0.019498, 0.005677, -0.00088558, 5.6921e-05),
    10: (-99.99, 0.048843, -0.061866, 0.034395, -0.0091933, 0.00084436, 7.0166e-05, -1.2828e-05),
    11: (2.6163, -0.029056, 0.024966, -0.01816, 0.010483, -0.0032538, 0.00049375, -2.8947e-05),
    12: (-5.3183, -0.0067189, -0.0024285, 0.0017466, -0.00045858, 6.0997e-05, -4.0675e-06, 1.0964e-07),
    13: (-0.1512, -0.044153, 0.0078862, -0.0012337, 0.00010332, -3.9068e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.8417, 0.9648, 1.53),  # 1
    (1.5585, 0.8238, None),
    (2.6163, 0.42, 1.62),
    (2.0313, 0.8264, None),
    (0.0, 0.085, None),  # 5
    (18.8067, 1.056, 1.53),
    (-2.7705, 0.4065, None),
    (3.0233, 0.7801, 1.53),
    (6.5733, 0.4127, None),
    (-9.9173, 0.7102, 1.53),  # 10
    (-4.8276, 0.4009, None),
    (1.928, 1.45, 1.53),
    (2.9809, 0.5905, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.8531, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
