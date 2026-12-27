"""US11300764B2/example-10: zoom lens, 14 elements, 16.503 to 77.777 mm, f/3.61 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d25
    1: (16.503, 3.61, 0.8, 19.04, 2.499, 8.19, 14.585),
    2: (36.546, 4.84, 12.167, 5.621, 4.521, 19.285, 14.988),
    3: (77.777, 5.77, 32.605, 1.169, 3.573, 30.369, 16.619),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -5.0917286e-05, 1.2781851e-05, -3.2468558e-09, -9.9764766e-08, 2.5347225e-09, 2.4339282e-10, -9.2161232e-12),
    7: (0.0, -8.807547e-05, 2.4829902e-05, -1.1836899e-06, -1.0715768e-07, 2.4607403e-08, 2.521892e-10, -1.1775357e-10),
    11: (0.0, -2.1379959e-04, -5.0991835e-06, 3.3263984e-06, 1.9812913e-08, -2.2830503e-08, -4.3353828e-10, 1.1269996e-11),
    12: (0.0, -2.041389e-04, -7.8919736e-06, 3.5371433e-06, 5.5232556e-08, -3.4472923e-08, -5.6005695e-10, 1.2018373e-10),
    14: (0.0, -5.6765193e-05, -1.3128489e-06, -1.0972584e-06, 2.8407847e-08, 1.0487077e-08, -2.7278899e-09, -1.2685596e-10),
    15: (0.0, -4.465519e-05, 4.834302e-07, -2.4736241e-06, 3.550158e-07, -1.9909438e-08, -4.5520823e-09, 3.1668339e-10),
    19: (0.0, -1.0074194e-04, -5.355374e-08, 5.6518125e-06, -2.5162466e-06, 4.3729982e-07, -3.2450348e-08, 7.6894063e-10),
    20: (0.0, 2.4509451e-05, 7.1248534e-06, 3.5612444e-06, -2.0291991e-06, 3.4086074e-07, -2.1485957e-08, 2.8683412e-10),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.51724, 1.5, (1.84666, 23.78)),  # 1
        (55.36877, 5.023, (1.6485, 53.02)),
        (315.13587, 0.15, None),
        (53.12546, 4.604, (1.72818, 52.65)),
        (223.06908, d5, None),  # 5
        (416.61482, 1.5, (1.80139, 45.45)),
        (12.08307, 5.872, None),
        (-31.48789, 0.7, (1.79921, 48.08)),
        (67.98488, 4.02, (1.793, 25.35)),
        (-21.48315, 0.651, None),  # 10
        (-24.95184, 1.2, (1.85135, 40.1)),
        (-53.43944, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (15.38319, 4.983, (1.68948, 31.02)),
        (-56.10848, 0.854, None),  # 15
        (193.00748, 0.6, (1.81718, 25.31)),
        (10.21793, 2.123, (1.53291, 63.71)),
        (16.53024, 1.768, None),
        (14.54004, 4.814, (1.53775, 74.7)),
        (-17.19165, d20, None),  # 20
        (-893.74776, 2.227, (1.89286, 20.36)),
        (-33.6606, 0.61, (1.738, 32.33)),
        (16.84692, d23, None),
        (-76.65356, 4.39, (1.516, 59.57)),
        (-26.9579, d25, None),  # 25
        (0.0, 2.85, (1.5168, 64.2)),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
