"""Projection zoom lens with an image inside, 24 elements, 1 to 1.1 mm, f/2.3 to 2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.05  # no value depends on it

POSITIONS = {  # d24, d27, d41
    1: (19.0617, 2.6127, 0.4426),
    2: (17.7617, 3.0748, 1.2805),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.225113995, 0.04078206970971, -0.01029611586261, 0.001219136602448, 0.0007714348774718, -0.0004381220874062, 6.695836100525e-05, 1.289009157126e-05, -5.708132173552e-06, 2.767828465335e-07, 1.575891744475e-07, -2.217430364705e-08, -1.632025351915e-09, 4.787132738025e-10, -4.346528470295e-12, -4.609643139421e-12, 2.07643395672e-13, 1.701779024468e-14, -1.119044791823e-15),
    2: (-1.000006476, 0.04562913857034, -0.01768296231952, 0.004239787472868, -0.0002036276994739, -0.0001043807372894, -3.38844702399e-06, 1.091638561105e-05, -2.162827114907e-06, -5.970808317124e-08, 8.779653526991e-08, -1.093639086946e-08, -9.547105310545e-10, 3.351230658192e-10, -9.882660693808e-12, -3.997514614556e-12, 2.911775256315e-13, 1.731115657627e-14, -1.697873713881e-15),
    21: (0.0, 0.0, 0.005004136573258, 0.0006851533989804, -0.0005556502579869, -8.979456838413e-05, 6.148823443573e-05, -7.939843137776e-06, -2.719689149477e-06, 2.522233658455e-06, -3.214118403069e-07, -2.28273365274e-07, 4.941465422734e-08, 1.000876394834e-08, -2.635856040005e-09, -2.155975064582e-10, 6.448809896854e-11, 1.820931611667e-12, -6.073143246275e-13),
    22: (0.0, 7.432616553791e-19, 0.006875092512127, -0.0006081134384892, 0.0004662125312569, -0.0001895052830154, -0.0001216344007716, 5.710218424336e-05, 6.034489517835e-06, -5.508727031167e-06, 7.742392811421e-08, 2.640486319894e-07, -1.580023601232e-08, -6.740951807475e-09, 5.010322547961e-10, 8.612497299081e-11, -5.687116800705e-12, -4.185687874198e-13, 1.193683407097e-14),
}  # fmt: skip


def rows(d24, d27, d41):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (-6.6284, 1.1212, 1.53158),  # 1
        (-84.1523, 0.8303, None),
        (10.3688, 0.3604, 1.7725),
        (4.6543, 0.8971, None),
        (6.4853, 0.2503, 1.84666),  # 5
        (3.7121, 1.0193, None),
        (6.8064, 0.2202, 1.7725),
        (2.8709, 3.575, None),
        (-4.0765, 1.3617, 1.48749),
        (-14.7311, 0.095, None),  # 10
        (-9.671, 1.485, 1.51742),
        (-6.2153, 0.4064, None),
        (17.7119, 1.001, 1.80518),
        (-67.467, 0.1001, None),
        (0.0, 2.4026, 1.7725),  # 15
        (-11.8008, 8.636, None),
        (7.624, 2.4963, 1.497),
        (-7.624, 0.2603, 1.84666),
        (5.9111, 3.1627, 1.59282),
        (-9.0685, 0.9015, None),  # 20
        (-11.2155, 0.8009, 1.51633),
        (-7.8084, 5.3286, None),
        (13.7044, 1.7017, 1.84666),
        (-153.9463, d24, None),
        (9.6679, 0.2002, 1.84666),  # 25
        (4.4636, 1.5707, 1.8061),
        (-99.8276, d27, None),
        (97.0505, 0.1802, 1.84666),
        (4.2798, 0.963, 1.51633),
        (0.0, 1.3725, None),  # 30
        (0.0, 0.3531, None),
        (8.8092, 0.6701, 1.76182),
        (-13.7746, 2.416, None),
        (-4.5369, 0.1802, 1.717),
        (-21.6574, 0.841, 1.6516),  # 35
        (-3.6512, 0.489, None),
        (-3.2573, 0.2002, 1.83481),
        (7.2958, 1.3105, 1.497),
        (-6.1809, 0.2269, None),
        (28.5795, 1.5595, 1.497),  # 40
        (-4.7364, d41, None),
        (64.79, 0.6898, 1.84666),
        (-19.4998, 2.572, None),
        (0.0, 4.605, 1.51633),
        (0.0, 0.6007, 1.48749),  # 45
        (0.0, 0.0, None),  # 46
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
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
