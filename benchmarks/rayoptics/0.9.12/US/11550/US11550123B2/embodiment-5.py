"""Miniature camera lens, 6 elements, 4.23 mm, f/1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-8.9279, 0.19188, -0.19527, 0.28717, -0.38114, 0.4017, -0.30107, 0.1476, -0.04214, 0.005236),
    3: (35.3379, -0.06627, 0.05211, 0.091247, -0.38816, 0.60298, -0.50154, 0.21458, -0.03435, -0.00153),
    4: (-1.5847, -0.09561, 0.22351, -0.51137, 1.1854, -2.0357, 2.2952, -1.5945, 0.61947, -0.10269),
    5: (-20.4375, 0.013614, 0.049204, -0.01677, -0.0031, -0.10592, 0.32163, -0.36682, 0.19152, -0.03636),
    6: (-90.4168, -0.08145, 0.23779, -1.2516, 3.5472, -6.3181, 7.028, -4.7263, 1.7386, -0.26391),
    7: (-91.5615, -0.06075, -0.01327, -0.06687, 0.13015, -0.11742, -0.00592, 0.096926, -0.07006, 0.016439),
    8: (-99.0, -0.09862, -0.06393, 0.098944, 0.027019, -0.23613, 0.29101, -0.16832, 0.048343, -0.00559),
    9: (-26.8775, -0.04202, -0.13406, 0.24237, -0.2173, 0.12362, -0.04586, 0.010651, -0.0014, 7.83e-05),
    10: (-99.0, 0.017413, -0.11552, 0.11803, -0.05687, 0.013465, -0.00091, -0.00025, 5.38e-05, -3.2e-06),
    11: (-5.7047, -0.10175, 0.073764, -0.05082, 0.023282, -0.00515, 0.000298, 7.95e-05, -1.5e-05, 7.52e-07),
    12: (-1.9839, -0.11537, 0.051834, -0.01495, 0.003388, -0.00056, 6.19e-05, -4.3e-06, 1.7e-07, -2.9e-09),
    13: (-7.6073, -0.06799, 0.03052, -0.00981, 0.002175, -0.00034, 3.49e-05, -2.3e-06, 9.07e-08, -1.5e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5033, None),  # 1
    (1.8095, 0.7076, 1.55),
    (8.2671, 0.0597, None),
    (8.2166, 0.235, 1.67),
    (3.9111, 0.4544, None),  # 5
    (19.5743, 0.4092, 1.65),
    (-35.3093, 0.2723, None),
    (-112.473, 0.3044, 1.67),
    (6.239, 0.138, None),
    (-865.55, 0.9929, 1.55),  # 10
    (-1.5259, 0.7108, None),
    (-6.8094, 0.2901, 1.54),
    (1.7335, 0.3528, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3127, None),  # 15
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
