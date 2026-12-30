"""Miniature camera lens, 5 elements, 3.73 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36424, -0.1453049, 2.696712, -11.73094, 58.81596, -269.4325, 803.4752, -1203.561, -58.23002, 2845.13, -2238.472, -4600.722, 10005.65, -7162.798, 1819.016),
    2: (-59.62706, -0.06368449, 0.3487644, -2.75246, 9.814725, -31.3293, 80.63253, -29.58221, -642.9228, 2321.77, -3969.057, 3877.632, -2288.775, 865.9516, -196.5573),
    3: (-96.65256, 0.1537004, -2.019703, 3.913681, 4.447128, -22.77567, 12.30075, 41.68035, -32.83222, -58.00843, -3.597961, 198.8993, -170.5706, -5.713859, 34.15119),
    4: (5.802951, 0.03524475, -0.6011007, 1.090528, 2.007496, -5.054468, -3.043355, 32.93073, -69.23816, 76.32446, -57.19001, 44.99996, -18.65879, -17.59335, 13.968),
    5: (-101.0, -0.07220532, 0.6411465, -3.975474, 9.99289, -13.51219, 7.407089, 3.453274, 15.7206, -60.37336, 25.0529, 85.26076, -88.5684, 3.685518, 15.40239),
    6: (-3.121456, 0.01643911, -0.3635424, -0.06697115, -0.7880299, 4.926581, -5.461118, -3.821032, 2.72252, 16.97318, -9.78397, -26.83117, 29.13355, -3.310012, -3.345215),
    7: (-100.5514, -0.118638, -0.003624967, -2.16024, 5.220344, -2.714552, -5.713878, -0.1573289, 11.07374, 3.657656, -13.02345, -16.07939, 32.35545, -14.79291, 1.528057),
    8: (-12.16475, -0.5216901, 0.09619701, -0.1333915, 0.3619798, -0.931397, 0.9514933, -0.003089322, -0.3952526, -0.04745963, 0.2156599, -0.005014497, -0.06491661, 0.01557138, 0.001125423),
    9: (-35.42229, -0.1008795, -1.349945, -0.003214075, 3.224381, -2.099298, -0.7622673, 0.8201454, -0.1139213, 0.2624357, -0.2724135, 0.01566223, 0.06913282, -0.02864559, 0.003540012),
    10: (-4.350706, 0.03768165, -1.47278, 1.595263, 0.9833755, -2.354066, 0.9588273, 0.2156012, -0.1504308, 0.009937997, -0.06229863, 0.05217071, -0.01044471, -0.001385369, 0.0004857493),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1992, 0.4445, 1.533914),  # 1
    (186.0192, 0.1, None),
    (-2.4231, 0.3499, 1.633506),
    (-77.7023, 0.1245, None),
    (2.6169, 0.3998, 1.533914),  # 5
    (6.364, 0.6762, None),
    (5.8574, 0.4999, 1.533914),
    (0.9552, 0.0999, None),
    (1.2695, 0.3998, 1.533914),
    (2.0882, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.281969, None),  # 12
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
