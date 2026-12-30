"""Miniature camera lens, 8 elements, 3.54 mm, f/1.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.7296, 0.040883, -0.044157, 0.18839, -0.50178, 0.79361, -0.76935, 0.44476, -0.14103, 0.018793),
    2: (-27.375, 0.0063362, 0.12147, -0.7056, 1.5574, -2.12, 1.8829, -1.0523, 0.33224, -0.044806),
    3: (-4.9269, -0.0090596, 0.12056, -0.51646, 0.68463, -0.20391, -0.3478, 0.3944, -0.16281, 0.024946),
    4: (4.9547, -0.078039, 0.19333, -0.59551, 0.84539, -0.73648, 0.69053, -0.72671, 0.47353, -0.12059),
    5: (-60.6886, 0.39396, -1.9156, 6.2135, -14.694, 23.388, -24.575, 16.393, -6.2301, 1.0169),
    6: (-12.3945, -0.19143, 0.72247, -2.628, 6.2495, -10.329, 11.025, -7.0327, 2.4414, -0.35755),
    7: (-2.2649, -0.17397, 0.22302, -0.22671, -0.025114, 0.27543, -0.53915, 0.67659, -0.42056, 0.099446),
    8: (88.9201, -0.29928, 0.8002, -1.3028, 2.3521, -5.1318, 7.6847, -6.6101, 2.988, -0.55078),
    9: (-12.5425, -0.2781, 1.2086, -1.4939, -0.60264, 3.6642, -4.4221, 2.6135, -0.7672, 0.086478),
    10: (12.0193, -0.18485, 1.3331, -3.0669, 3.95, -3.1975, 1.6554, -0.53281, 0.096358, -0.0072732),
    11: (-8.2577, -0.30279, 1.086, -2.8669, 5.077, -6.2288, 5.1038, -2.6331, 0.7643, -0.094088),
    12: (-63.3255, -0.29705, 0.65637, -1.3648, 1.9972, -2.0769, 1.4755, -0.6686, 0.17238, -0.01906),
    13: (-28.0308, 0.13137, -0.48656, 0.76699, -0.95317, 0.72092, -0.31148, 0.073424, -0.0081467, 0.00027642),
    14: (-30.703, 0.058673, 0.006288, -0.15147, 0.16649, -0.090812, 0.0287, -0.0052978, 0.00052558, -2.1257e-05),
    15: (-6.1879, -0.55401, 0.61771, -0.48192, 0.29606, -0.13308, 0.039822, -0.0073619, 0.00075603, -3.2889e-05),
    16: (-9.3583, -0.22526, 0.19832, -0.13048, 0.058627, -0.017377, 0.0033089, -0.00038826, 2.5472e-05, -7.1244e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7343, 0.7009, 1.547),  # 1
    (4.9215, 0.1122, None),
    (5.8295, 0.2, 1.668),
    (3.0414, 0.1702, None),
    (2.2041, 0.2563, 1.547),  # 5
    (2.4075, 0.1101, None),
    (3.7874, 0.401, 1.547),
    (-12.1481, 0.1017, None),
    (-2.5427, 0.2, 1.658),
    (-5.2135, 0.0973, None),  # 10
    (4.7658, 0.3191, 1.658),
    (4.8146, 0.1396, None),
    (1.9297, 0.4725, 1.621),
    (3.924, 0.4446, None),
    (3.8772, 0.235, 1.537),  # 15
    (1.3192, 0.1673, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3522, None),  # 18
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
