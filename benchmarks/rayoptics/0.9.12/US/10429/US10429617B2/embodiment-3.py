"""US10429617B2/embodiment-3: miniature camera lens, 7 elements, 1.683 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.683 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.92775348, 5.416, (1.544, 55.96)),  # 1
    (3.42459803, 27.666, None),
    (-26.19092279, 15.434, (1.643, 22.47)),
    (-13.47344611, 4.662, None),
    (0.0, 0.2, None),  # 5: stop
    (9.8945363, 2.997, (1.535, 56.27)),
    (-6.259091598, 0.611, None),
    (-8.47870195, 0.684, (1.643, 22.47)),
    (8.114529866, 0.257, None),
    (12.99542944, 2.738, (1.544, 55.96)),  # 10
    (-5.496560088, 0.201, None),
    (-751.0405089, 2.411, (1.544, 55.96)),
    (-5.333336498, 0.076, None),
    (-6.930388612, 0.629, (1.643, 22.47)),
    (30.59020079, 1.733, None),  # 15
    (0.0, 1.4, (1.517, 64.2)),
    (0.0, 0.631, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.83672, 4.167888e-06, -8.449719e-09, 5.020418e-12, -9.898266e-16, 0.0, 0.0),
    2: (-0.8853498, -6.780155e-04, 1.897896e-05, -2.541926e-07, 1.240046e-09, -1.022898e-15, -4.220308e-25),
    3: (0.0, -3.430706e-05, 7.056856e-08, 8.159797e-10, 8.570506e-12, -5.166425e-14, -5.484024e-23),
    4: (-1.255837, 1.843762e-04, -1.785959e-06, 1.948013e-08, -4.445057e-11, 1.040584e-13, -4.51977e-25),
    6: (0.0, -2.066576e-04, -1.540397e-04, 1.40846e-05, -2.741701e-06, -1.922407e-18, -3.749878e-25),
    7: (0.0, 2.02525e-04, -4.016647e-04, 2.41262e-05, -1.115654e-06, -4.541726e-18, -3.748189e-25),
    8: (0.0, -3.352201e-03, -2.160954e-04, 2.42458e-05, 1.382826e-08, 4.492257e-19, -3.750357e-25),
    9: (0.0, -3.091858e-03, 1.377575e-04, -3.460604e-06, 1.078735e-08, 2.519247e-18, -3.747062e-25),
    10: (0.0, -2.744151e-04, 4.956075e-06, 2.092992e-06, -1.435937e-08, -1.526479e-18, -3.750219e-25),
    11: (0.0, 1.358191e-03, -4.592042e-06, 2.970272e-06, 1.702836e-07, -2.749622e-17, -3.750857e-25),
    12: (0.0, -1.825414e-04, -1.266936e-04, 5.146366e-06, -6.207953e-08, 2.52213e-17, -3.74892e-25),
    13: (0.0, 1.516125e-03, 4.207806e-06, 8.095212e-08, 7.793424e-08, -2.851015e-17, -3.754732e-25),
    14: (0.0, 1.502863e-03, 4.91233e-05, -5.968536e-07, -1.085917e-08, 1.080894e-17, -3.730828e-25),
    15: (0.0, -1.617167e-04, 1.812244e-06, -6.870529e-08, -8.048746e-09, 8.534476e-18, -3.792686e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
