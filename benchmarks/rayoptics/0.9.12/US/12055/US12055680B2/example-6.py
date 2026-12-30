"""Miniature camera lens, 7 elements, 4.69 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1408, 0.002381, 0.000606, 0.00022, -0.00177, 0.001688, -0.00076, 0.000183, -2.3e-05, 1.19e-06),
    2: (6.4502, -0.00724, 0.045012, -0.07402, 0.069925, -0.04234, 0.016483, -0.00397, 0.000535, -3.1e-05),
    3: (-6.3893, 0.03015, -0.01172, -0.02139, 0.02993, -0.02091, 0.008859, -0.00224, 0.000307, -1.7e-05),
    4: (-2.6595, -0.00589, 0.019379, -0.01547, 0.004306, 0.000238, -0.00033, 8.14e-05, -2.6e-05, 4.03e-06),
    5: (-0.274, -0.02076, 0.046118, -0.08238, 0.096629, -0.07007, 0.031378, -0.00841, 0.001238, -7.7e-05),
    6: (-73.8866, -0.00039, -0.0159, 0.013519, -0.00864, -0.00129, 0.006303, -0.00411, 0.001166, -0.00013),
    7: (84.5907, -0.06164, 0.026535, -0.07377, 0.11327, -0.11276, 0.072481, -0.02804, 0.005911, -0.00052),
    8: (-99.0, 0.16833, -0.98603, 2.1793, -2.7603, 2.1362, -1.0304, 0.30351, -0.05011, 0.003562),
    9: (-99.0, 0.29375, -1.1482, 2.3489, -2.7862, 2.0203, -0.91421, 0.2524, -0.03897, 0.002583),
    10: (99.0, 0.0895, -0.5953, 1.1658, -1.2595, 0.82297, -0.33366, 0.081943, -0.01113, 0.000639),
    11: (-1.5376, -0.03896, -0.14971, 0.30535, -0.35848, 0.24155, -0.09685, 0.022895, -0.00293, 0.000157),
    12: (-50.6034, 0.067725, 0.012486, -0.10501, 0.092093, -0.04227, 0.01169, -0.00195, 0.00018, -7.1e-06),
    13: (-2.0144, -0.39468, 0.30041, -0.17386, 0.073878, -0.02089, 0.003774, -0.00042, 2.59e-05, -6.9e-07),
    14: (-7.0995, -0.1699, 0.10174, -0.04803, 0.015029, -0.00283, 0.000318, -2.1e-05, 7.42e-07, -1.1e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6454, 1.2268, 1.55),  # 1
    (8.6759, 0.0532, None),
    (1.7007, 0.2646, 1.68),
    (1.2541, 0.349, None),
    (2.8788, 0.9132, 1.54),  # 5
    (7.9779, 0.4337, None),
    (15.5099, 0.3981, 1.54),
    (-681.174, 0.064, None),
    (-11.8748, 0.311, 1.68),
    (25.7137, 0.0499, None),  # 10
    (2.0524, 0.457, 1.62),
    (3.4389, 0.366, None),
    (2.1766, 0.35, 1.54),
    (1.5095, 0.2111, None),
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
