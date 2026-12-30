"""Projection lens with an image inside, 21 elements, 1 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-7.62729602, 0.000478040058, 0.00290392561, -0.000859836663, 0.000115950954, 3.01050271e-06, -2.95628805e-06, 1.9072093e-07, 3.46843295e-08, -4.46621896e-09, -1.13222509e-10, 3.71448978e-11, -7.63596306e-13, -1.08638235e-13, 4.63008814e-15),
    2: (-16.0, 0.0148344442, -0.0211538726, 0.0216299369, -0.0153953236, 0.0076664269, -0.00270972859, 0.000693607366, -0.000130181567, 1.79338303e-05, -1.79221477e-06, 1.26346526e-07, -5.95293417e-09, 1.68121971e-10, -2.15136085e-12),
    9: (0.0, 0.0, 0.00586605504, 0.000463046233, -0.000740310926, 8.91452104e-05, 1.27278478e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, 0.00593943661, -0.000367555194, -0.000385632484, 1.44490847e-05, 7.58669238e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (-3.71211803, -0.0167694089, 0.0216127853, -0.00303592567, -0.00910107684, 0.00783388631, -0.00282875871, 0.000419914103, 2.18734134e-05, -1.20602669e-05, -1.01279594e-06, 7.77098492e-07, -1.18559877e-07, 8.19144614e-09, -2.4980441e-10),
    22: (-1.249254719, -0.0192363004, 0.0306331387, -0.0120877481, 0.00216831346, 7.68536101e-05, 2.76727229e-05, -5.59898863e-05, 9.03971139e-06, 1.50077521e-06, -2.55049769e-07, -6.54162721e-08, 5.06837466e-09, 2.34973609e-09, -2.56837999e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.5341, 0.7825, 1.53158),  # 1
    (46.563, 1.3728, None),
    (13.4671, 0.5269, 1.8061),
    (6.0932, 1.9186, None),
    (16.1014, 0.3851, 1.90366),  # 5
    (4.4519, 2.7398, None),
    (-12.7527, 0.2932, 1.6779),
    (9.1944, 0.4059, None),
    (9.143, 0.7434, 1.491),
    (6.9267, 5.1684, None),  # 10
    (-176.0312, 1.271, 1.7495),
    (-9.0854, 0.0059, None),
    (15.7232, 0.7117, 1.5927),
    (75.8826, 9.3562, None),
    (32.5192, 1.3986, 1.437),  # 15
    (-9.8742, 0.0504, None),
    (20.654, 1.9164, 1.58913),
    (-6.9917, 0.315, 1.80518),
    (5.9697, 3.1861, 1.497),
    (-10.3964, 5.8531, None),  # 20
    (-5.0533, 0.7825, 1.491),
    (-3.9618, 0.0585, None),
    (13.8742, 1.0082, 1.80518),
    (72.8413, 9.7286, None),
    (-73.1289, 1.2988, 1.80518),  # 25
    (-14.1727, 18.7107, None),
    (85.1526, 0.3119, 1.8061),
    (15.2489, 0.7611, None),
    (-23.1418, 0.6989, 1.834),
    (-11.2386, 0.2019, None),  # 30
    (8.5165, 1.3487, 1.59282),
    (-74.3352, 5.4735, None),
    (0.0, 3.2226, None),
    (-5.6173, 0.2099, 1.76182),
    (5.6674, 1.2788, 1.497),  # 35
    (-7.6484, 0.006, None),
    (15.393, 0.79, 1.497),
    (-14.6789, 2.7502, None),
    (111.5253, 1.1007, 1.89286),
    (-9.2637, 3.5214, None),  # 40
    (0.0, 4.8908, 1.51633),
    (0.0, 0.0033, None),  # 42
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
