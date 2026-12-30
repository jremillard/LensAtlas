"""Miniature camera lens, 6 elements, 5.98 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.304, 0.01191, -0.019925, 0.070712, -0.11617, 0.11196, -0.059578, 0.014304, 0.00029731, -0.00059498),
    3: (25.4024, -0.013916, 0.17171, -0.49899, 1.0291, -1.4865, 1.4137, -0.8338, 0.2744, -0.038241),
    4: (-35.5001, -0.090432, 0.32512, -0.6526, 0.92961, -0.98113, 0.76049, -0.40874, 0.13456, -0.019881),
    5: (-64.026, 0.031968, 0.042168, -0.11258, 0.098104, 0.0026443, -0.13649, 0.17892, -0.10633, 0.024418),
    6: (-19.2518, -0.10635, -0.066526, 1.1299, -5.4815, 13.471, -20.649, 18.756, -8.9421, 1.6408),
    7: (-62.7484, -0.50251, 2.0813, -5.8413, 12.679, -21.416, 25.441, -20.041, 9.6268, -2.15),
    8: (-45.515, -0.40055, 1.3281, -2.2809, 0.93103, 5.2717, -13.506, 14.749, -7.7505, 1.5724),
    9: (-12.793, -0.23633, 0.58991, -1.2181, 2.0887, -2.4513, 1.9247, -1.0235, 0.35312, -0.060772),
    10: (0.0, 0.0017685, -0.054479, 0.15736, -0.3093, 0.3878, -0.28356, 0.11757, -0.025679, 0.0022979),
    11: (0.0, 0.011095, -0.029553, 0.075186, -0.11446, 0.10171, -0.052908, 0.015716, -0.0024491, 0.00015383),
    12: (19.0468, -0.099186, 0.053496, 0.006043, -0.025389, 0.018098, -0.0076658, 0.0020169, -0.00029311, 1.7673e-05),
    13: (0.0, -0.12973, 0.082016, -0.057902, 0.040898, -0.022677, 0.0084702, -0.0019932, 0.000265, -1.4961e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6412, None),  # 1
    (1.5368, 1.0871, 1.55),
    (-11.2356, 0.1076, None),
    (-8.2765, 0.24, 1.67),
    (3.9769, 0.597, None),  # 5
    (-5.7045, 0.296, 1.67),
    (-2.6652, 0.0786, None),
    (-4.8303, 0.24, 1.55),
    (5.66, 0.579, None),
    (-8.899, 0.3, 1.55),  # 10
    (-16.7028, 0.6, None),
    (-11.6636, 0.4652, 1.64),
    (27.1515, 0.1288, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.6106, None),  # 15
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
