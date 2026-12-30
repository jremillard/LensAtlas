"""Projection zoom lens with an image inside, 22 elements, 5.04 to 5.54 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d27, d29, d38, d42
    1: (8.2, 34.94, 11.39, 2.403678),
    2: (0.52, 39.83, 14.19, 2.399156),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.2785844, 0.00051363196, 1.9282104e-05, -1.5522586e-06, 2.763614e-08, 5.4455296e-10, -2.8041278e-11, 1.3564566e-13, 1.2138635e-14, -2.1439825e-16, -1.567964e-18, 6.8869848e-20, -2.5420557e-22, -7.2140822e-24, 5.9700704e-26, 0.0),
    2: (-8.2629733, 0.00088351477, -0.0001634453, 3.4467797e-05, -4.900041e-06, 4.8327031e-07, -3.389094e-08, 1.7228812e-09, -6.4228135e-11, 1.7571214e-12, -3.4864616e-14, 4.8798865e-16, -4.5657877e-18, 2.561603e-20, -6.5145943e-23, 0.0),
    9: (0.0, -2.6344945e-20, -5.1259253e-05, 1.2923735e-06, 2.6012112e-07, -1.657866e-08, -5.0137089e-10, 6.3956612e-11, -4.4717563e-13, -8.0543093e-14, 1.8489964e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -2.6084811e-20, -3.864996e-05, 1.903871e-06, 1.1778594e-07, -1.2858119e-08, 7.1975572e-12, 3.2500074e-11, -6.6603964e-13, -2.7238532e-14, 8.0396695e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.0481461e-20, 3.0436521e-05, -2.3887286e-06, -1.8872462e-07, 2.0081431e-08, 3.6725933e-10, -9.9245944e-11, 5.3803053e-13, 2.767642e-13, -4.8429363e-15, -4.4769733e-16, 1.0213063e-17, 4.0826059e-19, -6.9298633e-21, -1.6500075e-22),
    22: (0.0, -1.0178406e-19, 6.6321578e-05, -4.0709571e-06, -1.1562578e-07, 2.0009005e-08, -1.0882304e-10, -5.2254807e-11, 6.4933405e-13, 8.9068377e-14, -1.0312329e-15, -9.4576542e-17, 8.7025324e-19, 5.5326716e-20, -3.1679067e-22, -1.3433918e-23),
}  # fmt: skip


def rows(d27, d29, d38, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-26.2047, 3.6009, 1.491),  # 1
        (-124.5765, 2.7225, None),
        (66.4727, 2.8997, 1.7645),
        (35.1629, 11.5865, None),
        (100.0377, 2.1008, 1.834),  # 5
        (25.1969, 12.5444, None),
        (-216.6825, 1.599, 1.762),
        (33.1729, 11.1134, None),
        (99.7649, 4.443, 1.491),
        (71.2936, 6.7924, None),  # 10
        (704.4005, 8.4778, 1.72151),
        (-115.6459, 1.0, None),
        (537.5557, 7.0492, 1.71736),
        (-53.7523, 50.4678, None),
        (49.1037, 10.4873, 1.53775),  # 15
        (-54.2567, 2.9109, None),
        (73.0565, 13.0028, 1.55352),
        (-26.5434, 1.6458, 1.80518),
        (23.9746, 9.2135, 1.497),
        (-80.3603, 12.9439, None),  # 20
        (-88.6301, 5.9991, 1.491),
        (-62.4927, 1.6533, None),
        (72.6625, 8.5385, 1.84666),
        (-98.7668, 76.2255, None),
        (-122.4794, 3.0001, 1.80518),  # 25
        (85.3131, 16.2028, 1.58144),
        (-47.7758, d27, None),
        (91.07, 8.8828, 1.79952),
        (-158.1128, d29, None),
        (25.9719, 4.0286, 1.83481),  # 30
        (105.0397, 0.697, None),
        (141.6537, 2.8096, 1.74),
        (17.78, 8.5765, None),
        (-19.2744, 5.3939, 1.84666),
        (154.4601, 8.31, 1.53775),  # 35
        (-27.8657, 0.7735, None),
        (251.837, 5.8873, 1.53775),
        (-34.5506, d38, None),
        (68.1152, 12.1778, 1.89286),
        (-236.278, 16.0, None),  # 40
        (0.0, 25.0, 1.51633),
        (0.0, d42, None),  # 42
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
