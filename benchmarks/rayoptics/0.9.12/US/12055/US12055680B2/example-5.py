"""Miniature camera lens, 7 elements, 4.69 mm, f/1.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1425, 0.002402, 0.000574, 0.000234, -0.00178, 0.001705, -0.00077, 0.000186, -2.4e-05, 1.22e-06),
    2: (6.4682, -0.00727, 0.043759, -0.07152, 0.067045, -0.04025, 0.015538, -0.00371, 0.000497, -2.9e-05),
    3: (-6.553, 0.029976, -0.01145, -0.02138, 0.029911, -0.02091, 0.00887, -0.00225, 0.000308, -1.8e-05),
    4: (-2.6671, -0.00587, 0.018957, -0.01551, 0.004729, -0.00022, -4.9e-05, -2.7e-05, -2.3e-06, 1.95e-06),
    5: (-0.3477, -0.02179, 0.047152, -0.08366, 0.097908, -0.0711, 0.031902, -0.00856, 0.001262, -7.8e-05),
    6: (-75.0435, -0.00062, -0.0169, 0.014651, -0.009, -0.00136, 0.006454, -0.00422, 0.001203, -0.00013),
    7: (84.8101, -0.0619, 0.026457, -0.07476, 0.11545, -0.11526, 0.074286, -0.02884, 0.006107, -0.00054),
    8: (99.0, 0.1668, -1.0086, 2.2437, -2.8388, 2.1913, -1.055, 0.31049, -0.05126, 0.003646),
    9: (-87.9544, 0.27918, -1.1303, 2.3318, -2.7623, 1.9951, -0.89889, 0.24694, -0.03788, 0.002488),
    10: (52.5671, 0.072785, -0.55264, 1.0822, -1.158, 0.7504, -0.303, 0.074423, -0.01014, 0.000586),
    11: (-1.6694, -0.04041, -0.1143, 0.22685, -0.2687, 0.18093, -0.07188, 0.016741, -0.0021, 0.00011),
    12: (-59.2092, 0.085203, -0.00108, -0.10226, 0.094181, -0.04402, 0.012289, -0.00206, 0.000191, -7.5e-06),
    13: (-2.1161, -0.40922, 0.32101, -0.18745, 0.078315, -0.02156, 0.003783, -0.00041, 2.46e-05, -6.4e-07),
    14: (-6.7153, -0.17485, 0.10759, -0.05088, 0.015742, -0.00294, 0.000329, -2.2e-05, 7.73e-07, -1.2e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6699, 1.2132, 1.55),  # 1
    (9.0016, 0.0515, None),
    (1.7395, 0.2767, 1.68),
    (1.274, 0.349, None),
    (2.8863, 0.9002, 1.54),  # 5
    (8.0312, 0.4387, None),
    (15.4871, 0.4098, 1.54),
    (-110.491, 0.0617, None),
    (-11.9745, 0.3164, 1.68),
    (21.1897, 0.0499, None),  # 10
    (2.021, 0.4385, 1.62),
    (3.3516, 0.3696, None),
    (2.0718, 0.3545, 1.54),
    (1.4583, 0.2178, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.6824, None),  # 16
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
