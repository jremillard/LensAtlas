"""Miniature camera lens, 8 elements, 4.04 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0926, -0.00843, -0.00629, 0.014203, -0.06804, 0.13531, -0.15408, 0.099884, -0.03505, 0.005146),
    2: (-7.8417, -0.05401, -0.11253, 0.5897, -1.3715, 2.0028, -1.9076, 1.1387, -0.38511, 0.056189),
    4: (-4.9296, -0.05078, -0.19306, 0.76459, -0.96006, -0.24147, 2.3857, -3.2641, 2.0417, -0.50923),
    5: (-2.9269, 0.11092, -0.69443, 1.8143, -2.5858, 0.41928, 5.2014, -9.0582, 6.7597, -1.944),
    6: (-8.1943, 0.13272, -0.51777, 0.88166, -0.45074, -2.7401, 8.2302, -10.801, 7.3888, -2.1131),
    7: (-3.8315, -0.00307, -0.07488, 0.045034, 0.60709, -3.5874, 9.1978, -12.563, 9.0416, -2.6707),
    8: (66.2239, -0.09982, 0.11944, -1.2449, 5.6006, -15.951, 28.594, -31.332, 19.196, -4.9904),
    9: (30.6301, -0.13684, 0.10139, -0.62196, 1.3891, -2.0674, 1.9312, -0.81511, -0.08433, 0.142),
    10: (-99.0, -0.23436, 0.45243, -1.7013, 4.0966, -6.8412, 7.3436, -4.631, 1.4922, -0.17707),
    11: (39.1322, -0.23365, 0.46981, -1.2098, 2.1784, -2.622, 1.9728, -0.86915, 0.19102, -0.01251),
    12: (-35.4357, -0.15455, 0.10278, 0.25543, -1.4258, 2.9663, -3.3851, 2.191, -0.75402, 0.10751),
    13: (-99.0, -0.13113, -0.15169, 0.79894, -1.8345, 2.4601, -2.0189, 0.99857, -0.27215, 0.03128),
    14: (34.6662, -0.02485, -0.22697, 0.44062, -0.50985, 0.30227, -0.05803, -0.03353, 0.021201, -0.00342),
    15: (-9.5811, 0.020145, -0.10483, 0.14529, -0.09356, 0.020023, 0.008096, -0.00564, 0.001204, -9.1e-05),
    16: (-1.3559, -0.26016, 0.20973, -0.12957, 0.074708, -0.0288, 0.006525, -0.00082, 5.02e-05, -1e-06),
    17: (-12.523, -0.16927, 0.15281, -0.10834, 0.055159, -0.01965, 0.004709, -0.00072, 6.29e-05, -2.4e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8024, 0.6786, 1.55),  # 1
    (9.849, 0.0818, None),
    (0.0, 0.04, None),
    (7.575, 0.23, 1.67),
    (3.5754, 0.0591, None),  # 5
    (3.3111, 0.23, 1.67),
    (3.2113, 0.196, None),
    (8.3261, 0.4111, 1.55),
    (-12.4438, 0.1247, None),
    (39.0562, 0.216, 1.67),  # 10
    (8.3395, 0.1431, None),
    (-54.1567, 0.2577, 1.67),
    (-980.347, 0.1465, None),
    (9.1521, 0.4989, 1.55),
    (-1.83, 0.3057, None),  # 15
    (-3.3487, 0.3113, 1.54),
    (1.6443, 0.2783, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5311, None),  # 19
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
