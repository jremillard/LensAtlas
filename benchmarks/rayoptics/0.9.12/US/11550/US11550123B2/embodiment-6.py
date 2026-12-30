"""Miniature camera lens, 6 elements, 4.35 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-8.9809, 0.20547, -0.30789, 0.73082, -1.398, 1.8266, -1.5372, 0.79389, -0.22822, 0.027832),
    3: (35.5335, -0.06231, 0.078798, -0.10982, 0.19679, -0.33508, 0.38805, -0.27585, 0.10819, -0.01795),
    4: (-3.467, -0.08285, 0.10521, 0.028579, -0.29969, 0.54551, -0.53829, 0.30623, -0.09213, 0.011108),
    5: (-20.7127, 0.00904, 0.047708, -0.01493, 0.10051, -0.46773, 0.90278, -0.87823, 0.43044, -0.08342),
    6: (-99.0, -0.04617, -0.07701, 0.13478, -0.04727, -0.46842, 1.017, -0.94394, 0.41429, -0.06816),
    7: (-99.0, -0.05414, -0.06987, 0.1249, -0.23462, 0.32561, -0.34616, 0.25414, -0.10862, 0.019951),
    8: (19.9673, -0.09047, -0.05404, 0.02643, 0.18597, -0.42803, 0.43684, -0.23741, 0.066552, -0.00758),
    9: (-22.8696, -0.04481, -0.12634, 0.23563, -0.22558, 0.14046, -0.05729, 0.014519, -0.00205, 0.000123),
    10: (-99.0, 0.006654, -0.07417, 0.064329, -0.02129, -0.00024, 0.002331, -0.00071, 9.24e-05, -4.6e-06),
    11: (-5.8337, -0.10461, 0.075204, -0.05097, 0.022711, -0.00448, -1.4e-05, 0.000151, -2.3e-05, 1.13e-06),
    12: (-2.0177, -0.11219, 0.045457, -0.01027, 0.001681, -0.0002, 1.68e-05, -8.8e-07, 2.58e-08, -3.2e-10),
    13: (-7.3191, -0.06605, 0.027836, -0.00841, 0.001744, -0.00025, 2.39e-05, -1.5e-06, 5.25e-08, -8.4e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5037, None),  # 1
    (1.8201, 0.7245, 1.55),
    (8.5152, 0.0794, None),
    (8.7716, 0.2387, 1.67),
    (3.8823, 0.4485, None),  # 5
    (16.7185, 0.3832, 1.65),
    (931.0614, 0.25, None),
    (-66.5314, 0.2864, 1.67),
    (10.0, 0.1965, None),
    (-25.2424, 0.9347, 1.55),  # 10
    (-1.5321, 0.6667, None),
    (-7.9517, 0.3427, 1.54),
    (1.7199, 0.3794, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3393, None),  # 15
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
