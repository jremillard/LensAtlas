"""Miniature camera lens, 6 elements, 5.63 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0611, -0.00086839, 0.0017656, -0.0012418, -0.00077395, 0.0018774, -0.0015028, 0.00060968, -0.00012917, 1.1026e-05),
    2: (-97.6212, -0.027923, 0.038825, -0.029775, 0.010943, 0.00094871, -0.0031714, 0.0015118, -0.0003277, 2.8216e-05),
    3: (-8.3818, -0.055905, 0.066006, -0.017672, -0.047091, 0.081484, -0.065346, 0.029927, -0.0074789, 0.0007962),
    4: (-1.4864, -0.032614, 0.030067, 0.062132, -0.21587, 0.34338, -0.32635, 0.1886, -0.061117, 0.0085692),
    5: (-88.9467, -0.025235, -0.02032, 0.093531, -0.27693, 0.46108, -0.46713, 0.28295, -0.094468, 0.013401),
    6: (96.1952, -0.034772, -0.027625, 0.078933, -0.14204, 0.14785, -0.098975, 0.041494, -0.009791, 0.00099344),
    7: (-92.0913, -0.065684, 0.016684, -0.018634, 0.02431, -0.020087, 0.0054894, 0.001942, -0.0013021, 0.00018511),
    8: (-99.0, -0.065286, 0.01997, -0.020365, 0.023511, -0.016628, 0.0070431, -0.0017037, 0.00021562, -1.1058e-05),
    9: (-95.2008, -0.029729, 0.0076138, -0.023739, 0.023017, -0.012598, 0.0043051, -0.00091596, 0.0001104, -5.6708e-06),
    10: (-5.467, -0.020793, 0.010705, -0.014037, 0.0079693, -0.0022681, 0.00037211, -3.647e-05, 2.0125e-06, -4.863e-08),
    11: (-6.0075, -0.027438, -0.017458, 0.012274, -0.0030139, 0.0004055, -3.2828e-05, 1.5963e-06, -4.2914e-08, 4.8797e-10),
    12: (-15.1161, -0.036071, 0.0083754, -0.001247, 6.7244e-05, 9.1734e-06, -2.1142e-06, 1.7598e-07, -6.8108e-09, 9.9945e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.2234, 1.1062, 1.55),  # 1
    (15.8704, 0.1053, None),
    (6.0882, 0.2708, 1.67),
    (3.2488, 0.438, None),
    (15.4408, 0.5819, 1.54),  # 5
    (35.747, 0.2376, None),
    (-21.0701, 0.5227, 1.67),
    (9263.2776, 0.3341, None),
    (25.4006, 1.0325, 1.55),
    (-1.6813, 0.3388, None),  # 10
    (-2.6979, 0.4204, 1.54),
    (2.6017, 0.3208, None),
    (0.0, 0.1621, 1.52),
    (0.0, 0.789236, None),  # 14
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
print(json.dumps(out))
