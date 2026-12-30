"""Miniature camera lens, 7 elements, 3.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1192, -0.01624, 0.070344, -0.26148, 0.54968, -0.73946, 0.62268, -0.32092, 0.090937, -0.01072),
    2: (-16.4815, -0.06319, 0.011604, 0.097205, -0.32132, 0.54132, -0.56494, 0.35854, -0.12624, 0.018889),
    3: (-7.9765, -0.13608, 0.18562, -0.39985, 1.5701, -3.8963, 5.7667, -5.0323, 2.4024, -0.48255),
    4: (-3.4895, -0.07954, -0.02591, 1.0713, -5.2608, 16.271, -32.328, 39.608, -27.157, 8.0043),
    5: (37.5886, -0.07924, 0.16525, -1.3571, 5.3378, -11.373, 20.927, -19.571, 9.7706, -1.8691),
    6: (-99.0, -0.22401, 0.4203, -1.9596, 5.6196, -10.869, 13.811, -10.781, 4.6252, -0.83228),
    7: (-62.8799, -0.30103, 0.56466, -1.9663, 4.639, -7.452, 7.9855, -5.2942, 1.9057, -0.28973),
    8: (47.7653, -0.18959, 0.23251, -0.25152, -0.1855, 0.95978, -1.4359, 1.1311, -0.47758, 0.086829),
    9: (87.3608, -0.16698, 0.10682, 0.28352, -1.0654, 1.4622, -1.0733, 0.39277, -0.03508, -0.01015),
    10: (-64.7304, -0.19234, 0.054477, 0.16822, -0.35857, 0.29158, -0.108, 0.025089, -0.00829, 0.001816),
    11: (41.4357, -0.02341, -0.24441, 0.49879, -0.63858, 0.49699, -0.26359, 0.10016, -0.02495, 0.002975),
    12: (-11.0587, -0.00313, -0.08894, 0.20153, -0.22562, 0.14146, -0.05143, 0.010732, -0.00119, 5.31e-05),
    13: (-1.3581, -0.30455, 0.31545, -0.26327, 0.18306, -0.08355, 0.023428, -0.00392, 0.00036, -1.4e-05),
    14: (-15.7143, -0.15685, 0.13077, -0.08316, 0.036409, -0.01067, 0.001972, -0.00021, 9.99e-06, -5.5e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6412, 0.6986, 1.55),  # 1
    (5.758, 0.1426, None),
    (5.4284, 0.23, 1.67),
    (3.4584, 0.2055, None),
    (13.0646, 0.4471, 1.55),  # 5
    (-17.9056, 0.065, None),
    (39.544, 0.2793, 1.67),
    (16.3602, 0.1737, None),
    (-12.1547, 0.2692, 1.67),
    (-18.7459, 0.1845, None),  # 10
    (10.5842, 0.4978, 1.55),
    (-1.7131, 0.2741, None),
    (-3.005, 0.3066, 1.54),
    (1.6121, 0.2976, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.5504, None),  # 16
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
