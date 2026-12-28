"""US10401599B2/example-5: wide-angle lens, 19 elements, -4.87 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = -4.87 / 2.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.782, 3.0043, (1.58313, 59.46)),  # 1: stop
    (12.169, 15.4826, None),
    (-3621.7257, 2.1452, (1.744, 44.79)),
    (13.0064, 13.6497, None),
    (-15.6801, 8.5833, (1.8515, 40.78)),  # 5
    (-21.2082, 0.2575, None),
    (28.9424, 6.7889, (1.8515, 40.78)),
    (-69.8015, 4.9862, None),
    (-28.7629, 5.9785, (1.6398, 34.47)),
    (-86.7152, 0.536, None),  # 10
    (-45.4911, 8.5842, (1.497, 81.61)),
    (-13.4355, 0.8429, (1.56732, 42.82)),
    (-21.207, 1.7605, None),
    (34.76, 5.9948, (1.497, 81.61)),
    (-16.8665, 0.9236, (1.84666, 23.78)),  # 15
    (-569.5497, 24.7355, None),
    (55.8667, 6.5598, (1.58313, 59.46)),
    (-26.576, 32.4035, None),
    (52.8206, 7.1444, (1.84666, 23.78)),
    (-115.7855, 20.9424, None),  # 20
    (-36.5731, 1.4808, (1.51742, 52.43)),
    (50.377, 12.9414, None),
    (-97.321, 2.4765, (1.84666, 23.78)),
    (-40.8973, 17.6979, None),
    (39.37, 3.8191, (1.59522, 67.73)),  # 25
    (-103.2555, 15.7552, None),
    (16.0221, 1.4848, (1.5927, 35.31)),
    (13.7146, 5.2389, None),
    (-18.3762, 0.8064, (1.84666, 23.78)),
    (66.3341, 7.2751, (1.497, 81.61)),  # 30
    (-22.7622, 0.6034, None),
    (54.4943, 4.2959, (1.497, 81.61)),
    (-34.9174, 17.2741, None),
    (50.8073, 3.6582, (1.89286, 20.36)),
    (-386.5853, 15.4506, None),  # 35
    (0.0, 21.4592, (1.51633, 64.14)),
    (0.0, -0.014746, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1.0424970836, -1.30822114e-05, 1.93715848e-05, -1.4264852e-06, 2.80668296e-08, 8.44435005e-10, -3.52786084e-11, 8.48069111e-14, 1.95519057e-14, -2.93295577e-16, -4.98540342e-18, 1.38633039e-19, -6.41898871e-21, 5.07613214e-23, 5.9842775e-24),
    2: (-1.00464477455, 6.76436187e-04, -1.93860437e-04, 5.06960614e-05, -7.66636566e-06, 8.22019334e-07, -6.37914746e-08, 3.55178767e-09, -1.43780033e-10, 4.35656051e-12, -9.31634067e-14, 1.32335727e-15, -2.03861563e-17, -3.66965968e-19, 2.00854295e-20),
    17: (-15.9999933, -2.89594937e-04, 8.4665831e-05, -8.85316522e-06, 1.09026833e-06, -2.33722201e-07, 3.00160084e-08, -1.87494972e-09, 3.0473452e-11, 1.53300627e-12, 8.95351759e-14, -1.82354343e-14, 8.30941538e-16, -1.46593314e-17, 7.3912733e-20),
    18: (-2.93103155, -4.2912632e-04, 1.12947942e-04, -3.44746862e-06, -6.59037208e-07, 7.37017992e-08, -4.56157942e-09, 2.77584717e-10, -1.13036456e-11, 2.20630456e-14, 7.55267952e-16, 8.88117133e-16, -5.00518447e-17, 1.3164633e-18, -1.84516502e-20),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
