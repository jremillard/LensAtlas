"""Miniature camera lens, 6 elements, 6.02 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3106, 0.015439, -0.04658, 0.16537, -0.31232, 0.35882, -0.25176, 0.10482, -0.023462, 0.0020963),
    3: (24.5266, -0.018791, 0.24666, -0.87032, 1.9542, -2.8276, 2.5942, -1.4553, 0.45454, -0.060394),
    4: (-36.7076, -0.088572, 0.37096, -0.97792, 1.8506, -2.4178, 2.0979, -1.1477, 0.3578, -0.048254),
    5: (-61.2488, 0.048846, -0.075035, 0.43052, -1.5931, 3.3468, -4.236, 3.1926, -1.3246, 0.23317),
    6: (-27.0097, -0.091969, -0.20701, 2.0275, -9.9259, 28.507, -52.3, 58.531, -36.172, 9.4221),
    7: (-54.507, -0.52637, 2.1206, -5.8655, 12.788, -22.593, 28.945, -24.55, 12.319, -2.767),
    8: (-32.4684, -0.4332, 1.6902, -4.3713, 8.9575, -15.817, 21.172, -18.92, 9.9382, -2.3256),
    9: (-25.6239, -0.23021, 0.58546, -0.9962, 1.0368, -0.332, -0.64385, 0.97874, -0.56227, 0.12171),
    10: (0.0, 0.0056197, -0.029513, 0.07824, -0.1226, 0.1216, -0.0766, 0.029746, -0.0065137, 0.00061824),
    11: (0.0, -0.0023724, 0.0045886, -0.011967, 0.023638, -0.028453, 0.020039, -0.0081271, 0.0017536, -0.00015537),
    12: (17.3088, -0.10798, 0.03955, 0.0092166, -0.012054, -0.00097333, 0.0044466, -0.001891, 0.00033036, -2.1511e-05),
    13: (0.0028, -0.14826, 0.12615, -0.13114, 0.10865, -0.061376, 0.022262, -0.004965, 0.00062012, -3.3122e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6412, None),  # 1
    (1.5469, 1.1049, 1.55),
    (-10.9451, 0.1066, None),
    (-8.0874, 0.2432, 1.67),
    (3.903, 0.5928, None),  # 5
    (-6.0147, 0.3201, 1.67),
    (-2.4694, 0.0757, None),
    (-5.0506, 0.2477, 1.55),
    (4.661, 0.4288, None),
    (114.2101, 0.3, 1.55),  # 10
    (24.078, 0.6, None),
    (-9.6056, 0.4947, 1.64),
    (11.9275, 0.1668, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.6487, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
