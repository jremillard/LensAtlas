"""US11125983B2/example-3: zoom lens, 24 elements, 9.603 to 425.814 mm, f/2.06 to 4.04. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d10, d12, d19, d22, d25
    1: (9.603, 2.06, 1.2, 1.2, 49.285, 96.09, 1.198),
    2: (101.23, 2.06, 40.215, 69.899, 2.025, 15.175, 21.66),
    3: (425.814, 4.04, 38.966, 92.346, 10.563, 5.023, 2.075),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    28: (0.0, 1.272676e-06, 3.6654463e-09, -3.28148e-11, 1.9124227e-13, -8.0478127e-16, 2.3664959e-18, -4.5218264e-21, 4.9870538e-24, -2.39059e-27),
    32: (0.0, 4.7415505e-07, 6.5877762e-09, -6.9216211e-11, 4.3338142e-13, -1.9572115e-15, 6.5784048e-18, -1.5503257e-20, 2.2423809e-23, -1.4628348e-26),
}  # fmt: skip


def rows(d10, d12, d19, d22, d25):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2758.42359, 2.98, (1.804, 46.53)),  # 1
        (152.67265, 1.787, None),
        (155.78881, 15.0, (1.43387, 95.18)),
        (-579.43924, 10.554, None),
        (311.40157, 6.877, (1.437, 95.1)),  # 5
        (-2543.96177, 0.12, None),
        (172.37716, 10.4, (1.43387, 95.18)),
        (0.0, 0.12, None),
        (123.68284, 13.41, (1.43387, 95.18)),
        (0.0, d10, None),  # 10
        (2719.51051, 2.27, (1.55032, 75.5)),
        (526.8988, d12, None),
        (242.77714, 1.05, (2.001, 29.13)),
        (23.20915, 7.158, None),
        (-62.9748, 4.2, (1.89286, 20.36)),  # 15
        (-27.163, 1.01, (1.8919, 37.13)),
        (262.01725, 0.3, None),
        (50.90026, 3.904, (1.92286, 20.88)),
        (-1873.9486, d19, None),
        (-88.84343, 0.91, (1.76385, 48.49)),  # 20
        (157.114, 1.6, (1.92286, 20.88)),
        (1415.06905, d22, None),
        (-64.30288, 1.18, (1.90043, 37.37)),
        (124.49, 3.41, (1.89286, 20.36)),
        (-223.3061, d25, None),  # 25
        (0.0, 1.0, None),  # 26: stop
        (73.95141, 8.154, (1.76385, 48.49)),
        (-55.93924, 0.171, None),
        (65.49849, 8.29, (1.43875, 94.66)),
        (-47.736, 1.24, (1.95906, 17.47)),  # 30
        (-128.25888, 3.375, None),
        (-100.54918, 1.0, (1.8061, 40.93)),
        (53.98672, 0.399, None),
        (49.88468, 2.736, (1.95906, 17.47)),
        (89.66151, 44.161, None),  # 35
        (118.02446, 3.68, (1.85478, 24.8)),
        (-118.02446, 1.019, None),
        (41.7308, 8.31, (2.001, 29.13)),
        (21.419, 12.3, (1.48749, 70.24)),
        (-21.419, 0.98, (1.91082, 35.25)),  # 40
        (116.06433, 7.692, None),
        (269.35684, 5.898, (1.56883, 56.04)),
        (-27.85993, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 33.0, (1.60859, 46.44)),  # 45
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 13.497, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
