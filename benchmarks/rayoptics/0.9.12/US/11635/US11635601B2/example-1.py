"""US11635601B2/example-1: zoom lens, 17 elements, 45.95 to 97.97 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d3, d12, d28
    1: (45.95, 4.1, 1.77, 20.15, 4.0),
    2: (63.82, 4.1, 10.67, 12.96, 13.57),
    3: (97.97, 4.11, 24.93, 5.26, 25.06),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, 3.0320507e-06, 7.7238248e-09, -5.6674531e-11, 7.7710768e-14, 4.0020465e-16, -1.4412121e-18, 1.5225693e-21),
    7: (0.0, 2.0975509e-06, 3.6773521e-09, -3.9337229e-11, 4.7729609e-14, 2.3293492e-16, -5.2998395e-19, 3.1541188e-22),
    14: (0.0, -4.8903066e-06, -1.7950741e-09, 1.520245e-11, 8.543941e-14, -3.3109941e-16, -3.1184262e-18, 1.116161e-20),
    15: (0.0, 2.6929775e-06, -9.7459299e-10, 5.215692e-11, -1.1283672e-13, -2.9372467e-17, -2.4518032e-18, 9.2207161e-21),
    19: (0.0, 1.5879642e-06, 1.8183323e-09, 4.5043089e-11, -2.3033303e-13, -6.4311905e-16, 8.6767356e-18, -2.1736388e-20),
}  # fmt: skip


def rows(d3, d12, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.6741, 2.4, (1.91082, 35.25)),  # 1
        (38.95, 12.12, (1.62041, 60.37)),
        (583.494, d3, None),
        (248.6187, 1.4, (2.00069, 25.46)),
        (30.1278, 7.17, None),  # 5
        (-110.0929, 4.47, (1.58254, 59.47)),
        (-59.8535, 0.3, None),
        (-57.0972, 2.41, (1.48749, 70.24)),
        (32.052, 7.51, (1.84666, 23.78)),
        (-160.8127, 9.71, None),  # 10
        (-45.0287, 1.05, (1.6516, 58.55)),
        (0.0, d12, None),
        (0.0, 3.92, None),  # 13: stop
        (36.1835, 5.9, (1.6935, 53.2)),
        (-84.0797, 3.48, None),  # 15
        (-197.3116, 1.21, (1.64769, 33.79)),
        (22.42, 8.15, (1.43875, 94.66)),
        (-56.6881, 2.1, None),
        (-94.342, 0.65, (1.62426, 23.06)),
        (-68.2903, 1.7, (1.48749, 70.24)),  # 20
        (52.5621, 3.5, None),
        (33.2947, 9.1, (1.497, 81.54)),
        (-39.98, 1.0, None),
        (-226.435, 1.31, (1.67003, 47.23)),
        (79.861, 3.53, (1.5168, 64.2)),  # 25
        (-150.0015, 16.49, None),
        (-18.8732, 1.2, (1.90043, 37.37)),
        (-38.0255, d28, None),
        (-78.5658, 4.0, (2.00272, 19.32)),
        (-51.6519, 23.66, None),  # 30
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
