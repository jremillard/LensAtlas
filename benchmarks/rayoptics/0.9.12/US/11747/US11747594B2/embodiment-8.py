"""Miniature camera lens, 7 elements, 7.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.0365, -0.0010342, -0.000668, -0.00107, 0.00086413, -0.00052934),
    3: (-30.0, 0.0018735, 0.0016047, -0.000671, -0.00067983, 0.00028628),
    4: (-30.0, 0.016664, 0.0083272, -0.001877, 0.00034113, 0.00088339),
    5: (8.48, 0.01141, 0.0048633, 0.0030587, -0.0027835, 0.0026835),
    6: (25.0, -0.04419, -0.032431, -0.008061, -0.012837, 0.0045682),
    7: (1.6463, -0.010866, -0.017633, -0.015778, 0.00024465, 0.0017129),
    8: (0.9707, 0.042638, 0.018684, -0.003281, -0.0011031, 0.0020125),
    9: (6.7754, -0.02118, 0.0006597, -0.003058, -0.0016391, -0.00034133),
    10: (10.4892, -0.093868, -0.023423, -0.006059, -0.0055233, 0.00063734),
    11: (25.0, -0.037199, -0.006325, 0.0009081, 0.00080837, 0.00034748),
    12: (2.8953, 0.0052947, -0.011703, -0.003208, 0.001077, -0.00020716),
    13: (2.2343, 0.013741, -0.01037, -0.001176, 0.000909, -4.5204e-05),
    14: (-3.6511, 0.0081915, -0.000624, 0.0002094, -2.7469e-05, -9.3849e-07),
    15: (1.5351, 0.0041361, -0.000422, 9.412e-05, 8.8833e-06, -1.7981e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6379, None),  # 1
    (1.8142, 0.9649, 1.55),
    (-21.3769, 0.2214, None),
    (-14.1026, 0.23, 1.67),
    (3.6804, 0.7202, None),  # 5
    (-29.2133, 0.335, 1.64),
    (-3.2695, 0.0539, None),
    (-2.8551, 0.2037, 1.55),
    (-7.0546, 0.4037, None),
    (-6.5544, 0.2, 1.55),  # 10
    (-14.4202, 0.4076, None),
    (-3.1413, 0.2974, 1.64),
    (-3.1799, 1.1077, None),
    (-2.0377, 0.4217, 1.54),
    (-4.3817, 0.2526, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.5, None),  # 17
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
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
