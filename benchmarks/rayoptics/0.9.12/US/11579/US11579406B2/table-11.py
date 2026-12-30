"""Miniature camera lens, 8 elements, 6.66 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1505, -0.0015427, -0.0010518, 0.00075507, -0.00040269, -2.9619e-05, 8.2911e-05, -2.8787e-05, 3.3586e-06, -8.4042e-08),
    2: (0.0, -0.0049928, 0.014852, -0.022292, 0.01936, -0.01033, 0.0034126, -0.00068069, 7.4997e-05, -3.4952e-06),
    3: (0.0, -0.0037808, 0.019992, -0.034799, 0.031753, -0.017183, 0.0056998, -0.0011363, 0.00012595, -6.0941e-06),
    4: (-1.4602, -0.019064, 0.031355, -0.072328, 0.086414, -0.05903, 0.024351, -0.0060186, 0.00082175, -4.7759e-05),
    5: (16.7925, -0.016887, 0.02942, -0.055938, 0.06843, -0.049058, 0.021178, -0.0054183, 0.00075515, -4.4015e-05),
    6: (1.4037, -0.0075857, 0.019006, -0.029515, 0.03735, -0.031492, 0.016799, -0.0055318, 0.0010524, -8.768e-05),
    7: (-1.2372, -0.015087, 0.0011923, -0.00079116, -0.0014134, 0.0012554, 3.8067e-05, -0.00045135, 0.00023812, -3.7996e-05),
    8: (11.4948, -0.012377, 0.0021703, -0.0070602, 0.00909, -0.007331, 0.0038543, -0.0012257, 0.00024711, -2.5929e-05),
    9: (51.386, -0.01742, 0.0049608, -0.016739, 0.026427, -0.02805, 0.018652, -0.0074894, 0.0016597, -0.00015432),
    10: (0.0, -0.027698, 0.0096764, -0.012804, 0.012079, -0.0082103, 0.0036258, -0.0009837, 0.00014899, -9.5548e-06),
    11: (0.0, -0.037218, 0.0033705, 0.0024319, -0.0016607, 0.00042383, -5.1809e-05, 1.3151e-06, 3.339e-07, -2.3969e-08),
    12: (-15.8798, -0.0087748, -0.012505, 0.008972, -0.0033414, 0.00075754, -0.00010953, 9.8975e-06, -5.0868e-07, 1.133e-08),
    13: (0.0, 0.022699, -0.015504, 0.0041926, -0.00084527, 0.00011628, -1.148e-05, 8.7087e-07, -4.3677e-08, 9.7831e-10),
    14: (0.0, 0.044036, -0.010194, 0.00061446, 0.00017733, -5.8166e-05, 8.2906e-06, -6.4117e-07, 2.5901e-08, -4.2851e-10),
    15: (0.0, -0.01393, -0.00083354, 0.00080414, -0.00012285, 9.8274e-06, -4.7432e-07, 1.3941e-08, -2.3081e-10, 1.6541e-12),
    16: (-1.0, -0.038646, 0.0074231, -0.0012114, 0.00013972, -1.0716e-05, 5.2744e-07, -1.587e-08, 2.6486e-10, -1.8788e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6611, 0.9077, 1.55),  # 1
    (18.9867, 0.05, None),
    (17.1904, 0.2334, 1.55),
    (11.2941, 0.051, None),
    (13.087, 0.28, 1.67),  # 5
    (4.8858, 0.1824, None),
    (5.5877, 0.3409, 1.65),
    (7.2714, 0.4973, None),
    (-18.5703, 0.6327, 1.55),
    (-12.6557, 0.5644, None),  # 10
    (5.0441, 0.465, 1.67),
    (4.4751, 0.4159, None),
    (11.32, 0.7261, 1.55),
    (-5.2149, 0.7847, None),
    (-6.2759, 0.6297, 1.54),  # 15
    (3.8185, 0.3044, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5846, None),  # 18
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
