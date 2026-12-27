"""US11187877B2/example-5: zoom lens, 27 elements, 10.043 to 406.757 mm, f/2.07 to 3.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d4, d10, d12, d20, d25
    1: (10.043, 2.07, 10.895, 1.23, 2.343, 132.65, 4.939),
    2: (38.645, 2.0, 10.295, 4.528, 82.069, 46.471, 8.695),
    3: (406.757, 3.85, 10.895, 17.824, 120.436, 1.598, 1.305),
}

ASPHERES = {  # surface: K, A4, A6, ... A30
    13: (0.0, 5.9614168e-06, -3.0877714e-09, -5.486038e-12, 2.1201453e-14, -1.873683e-17, 5.7528952e-21, -1.1083101e-22, 7.3344116e-25, -7.2129359e-28, -2.6963198e-30, 1.7933407e-32, 9.8231368e-35, -1.1671524e-36, 2.3589541e-39),
}  # fmt: skip


def rows(d4, d10, d12, d20, d25):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1464.27783, 3.0, (1.804, 46.53)),  # 1
        (170.74464, 3.0, None),
        (180.02526, 15.5, (1.43387, 95.18)),
        (-379.24425, d4, None),
        (285.80465, 9.026, (1.43387, 95.18)),  # 5
        (-755.32654, 0.12, None),
        (190.10668, 9.064, (1.43875, 94.66)),
        (2238.89234, 0.12, None),
        (131.02269, 14.314, (1.43387, 95.18)),
        (-1473.16409, d10, None),  # 10
        (26644848.2049, 2.617, (1.497, 81.54)),
        (548.84551, d12, None),
        (-113.85913, 1.1, (1.90043, 37.37)),
        (23.40384, 6.314, None),
        (-111.67953, 3.238, (1.89286, 20.36)),  # 15
        (-34.62703, 0.97, (1.8919, 37.13)),
        (117.92433, 0.12, None),
        (46.9544, 7.642, (1.7552, 27.51)),
        (-40.46124, 0.96, (1.90525, 35.04)),
        (-140.39627, d20, None),  # 20
        (-107.38114, 4.883, (1.80518, 25.42)),
        (-25.5814, 0.97, (1.804, 46.53)),
        (320.50319, 4.068, None),
        (-32.72276, 0.96, (1.60311, 60.64)),
        (-179.89525, d25, None),  # 25
        (0.0, 1.893, None),  # 26: stop
        (-700.96934, 7.092, (1.53775, 74.7)),
        (-39.02435, 0.12, None),
        (198.73606, 5.846, (1.497, 81.54)),
        (-68.50423, 0.12, None),  # 30
        (155.06547, 5.442, (1.804, 46.53)),
        (-208.37294, 3.511, None),
        (72.22308, 8.279, (1.497, 81.54)),
        (-47.53229, 1.28, (1.84666, 23.78)),
        (7586.66386, 2.686, None),  # 35
        (-5737.35327, 1.19, (1.497, 81.54)),
        (98.05128, 3.262, None),
        (-108.29865, 1.2, (1.497, 81.54)),
        (593.39126, 42.518, None),
        (64.31883, 7.315, (1.60311, 60.64)),  # 40
        (-64.32259, 1.194, None),
        (61.04869, 5.738, (1.80518, 25.42)),
        (-46.56336, 1.111, (1.8515, 40.78)),
        (23.78843, 2.487, None),
        (40.18202, 9.71, (1.51633, 64.14)),  # 45
        (-17.67729, 1.39, (1.8515, 40.78)),
        (137.22042, 0.26, None),
        (67.49132, 6.436, (1.497, 81.54)),
        (-23.95696, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 50
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 12.483, None),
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
