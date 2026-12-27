"""US10698187B2/table-1: zoom lens, 28 elements, 4.668 to 58.586 mm, f/1.85 to 2.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, d21, d30, d33
    1: (4.668, 1.85, 0.7, 44.529, 9.498),
    2: (58.586, 2.66, 47.21, 5.768, 1.749),
}

ASPHERES = {  # surface: K, A3, A4, ... A11
    1: (0.0, 7.73319e-08, 2.1574272e-06, 6.8538e-09, -1.1993261e-09, 4.1083592e-11, -1.3620966e-12, 2.9609313e-14, -3.3115915e-16, 1.5754046e-18),
    3: (0.0, 1.2511589e-06, -1.2362781e-06, 1.720018e-07, -2.0836149e-08, 1.4165625e-09, -5.5095567e-11, 9.3002972e-13, 7.0894937e-16, -1.3733415e-16),
    12: (0.0, 3.1471918e-07, 9.993172e-07, 6.2756751e-08, -9.2537362e-09, 7.9132266e-10, -4.1967354e-11, 1.3194435e-12, -2.2782601e-14, 1.6628971e-16),
    35: (0.0, 7.5666665e-08, -2.9675868e-06, 7.5246634e-08, -2.4769474e-08, 4.8852246e-09, -5.4987517e-10, 3.6613236e-11, -1.3249378e-12, 1.9926583e-14),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (634.8339, 3.0, (1.801, 34.97)),  # 1
        (33.75712, 17.0, None),
        (124.11505, 2.0, (1.497, 81.54)),
        (56.42767, 16.0, None),
        (-72.37997, 1.945, (1.95375, 32.32)),  # 5
        (-203.08358, 0.3, None),
        (136.36991, 6.582, (1.84666, 23.78)),
        (-278.75785, 0.75, None),
        (-2214.28465, 6.344, (1.53775, 74.7)),
        (-94.01203, 6.165, None),  # 10
        (114.90374, 7.653, (1.43875, 94.66)),
        (-181.23707, 4.135, None),
        (-76.79981, 1.8, (1.801, 34.97)),
        (-125.8155, 0.12, None),
        (185.2122, 1.8, (1.95375, 32.32)),  # 15
        (64.62698, 16.603, (1.43875, 94.66)),
        (-57.45342, 0.12, None),
        (268.19846, 7.675, (1.43387, 95.18)),
        (-89.92154, 0.12, None),
        (54.86266, 4.51, (1.72916, 54.68)),  # 20
        (95.46056, d21, None),
        (39.34813, 0.8, (2.001, 29.13)),
        (15.52524, 4.862, None),
        (-33.35899, 0.8, (1.91082, 35.25)),
        (79.25759, 5.012, (1.80518, 25.42)),  # 25
        (-15.83685, 0.81, (1.7725, 49.6)),
        (73.32791, 0.12, None),
        (34.34982, 5.742, (1.69895, 30.13)),
        (-17.37568, 0.8, (1.95375, 32.32)),
        (-74.61052, d30, None),  # 30
        (-33.55731, 0.81, (1.72916, 54.68)),
        (59.29751, 2.386, (1.84661, 23.88)),
        (-1461.61713, d33, None),
        (0.0, 1.0, None),  # 34: stop
        (64.33975, 5.728, (1.8061, 40.88)),  # 35
        (-72.49509, 0.12, None),
        (132.25836, 5.132, (1.51742, 52.43)),
        (-44.17611, 1.0, (1.95375, 32.32)),
        (-232.64823, 34.53, None),
        (251.74948, 3.389, (1.84661, 23.88)),  # 40
        (-69.00499, 1.311, None),
        (41.82568, 6.077, (1.58913, 61.13)),
        (-51.65585, 1.0, (1.95375, 32.32)),
        (26.55522, 1.636, None),
        (30.91083, 9.581, (1.53775, 74.7)),  # 45
        (-26.27377, 1.0, (1.95375, 32.32)),
        (-89.88638, 0.12, None),
        (69.5812, 5.697, (1.48749, 70.24)),
        (-35.77275, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),  # 50
        (0.0, 4.94, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.882, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
