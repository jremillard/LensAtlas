"""Miniature camera lens, 6 elements, 6.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0814, -0.00066, -0.0004, -0.00037, 0.001102, -0.00094, 0.0, 0.0),
    3: (55.7334, -0.04916, 0.19938, -0.22582, 0.1175, -0.02371, 0.0, 0.0),
    4: (99.0, -0.07336, 0.29031, -0.31623, 0.16871, -0.03641, 0.0, 0.0),
    5: (1.0353, -0.00773, 0.18703, -0.18446, 0.21659, -0.11304, 0.0, 0.0),
    6: (9.0395, 0.054174, 0.018803, 0.18624, -0.08359, 0.022956, 0.0, 0.0),
    7: (-1.6116, 0.071153, -0.12875, 0.56357, -0.66874, 0.5214, 0.0, 0.0),
    8: (-99.0, -0.10475, -0.53112, 0.32833, 0.31546, -0.38015, 0.0, 0.0),
    9: (99.0, 0.15322, -0.75787, 0.92027, -0.50737, 0.10735, 0.0, 0.0),
    10: (-99.0, 0.063653, 0.029655, -0.02454, 0.002471, 0.000346, 0.0, 0.0),
    11: (-99.0, -0.09792, 0.22444, -0.1243, 0.028794, -0.00257, 0.0, 0.0),
    12: (-58.2276, -0.25109, 0.1867, -0.11169, 0.044883, -0.00976, 0.001023, -3.8639e-05),
    13: (-99.0, -0.1736, 0.08762, -0.03571, 0.007374, 6.88e-05, -0.00033, 4.2791e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6174, None),  # 1
    (1.5488, 0.96, 1.55),
    (-22.0271, 0.05, None),
    (40.1078, 0.23, 1.67),
    (3.4771, 0.3343, None),  # 5
    (4.454, 0.2439, 1.55),
    (2.6282, 0.472, None),
    (-12.9056, 0.23, 1.55),
    (29.2544, 0.0627, None),
    (-1000.0, 0.2864, 1.65),  # 10
    (-20.0, 1.1876, None),
    (-3.8902, 0.583, 1.55),
    (500.0, 0.2605, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3995, None),  # 15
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
