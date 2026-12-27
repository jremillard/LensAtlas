"""US11906715B2/example-1: camera lens, 13 elements, 30.89 mm, f/3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 30.89 / 3.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (131.2588, 2.0, (1.85108, 40.12)),  # 1
    (16.69358, 8.02, None),
    (-66.86544, 1.07, (1.497, 81.59)),
    (66.86544, 5.45, None),
    (438.52916, 3.05, (1.7847, 26.29)),  # 5
    (-99.19269, 4.69, None),
    (49.02177, 5.25, (1.7859, 44.21)),
    (-89.73855, 6.19, None),
    (30.26741, 1.29, (1.79952, 42.25)),
    (13.865, 6.75, (1.62299, 58.16)),  # 10
    (179.28363, 6.56, None),
    (0.0, 5.0, None),  # 12: stop
    (38.64477, 1.5, (1.95375, 32.32)),
    (12.429, 5.99, (1.497, 81.59)),
    (348.93176, 4.67, None),  # 15
    (-153.06892, 4.68, (1.58135, 59.38)),
    (-18.27655, 5.22, None),
    (-161.76271, 5.34, (2.00272, 19.32)),
    (-28.43, 1.21, (1.738, 32.33)),
    (42.00097, 3.9, None),  # 20
    (-67.54157, 1.02, (1.94595, 17.98)),
    (-425.65965, 3.05, None),
    (125.0308, 6.5, (1.56883, 56.06)),
    (-60.39887, 20.812, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, -2.8886874e-06, -6.5306725e-07, 2.0127359e-08, 1.3907664e-09, 1.3104211e-11, -2.3166044e-12, -1.5905045e-13, -3.5069163e-15, -4.01125e-17, -1.3482658e-18, 2.3430938e-18, 7.8738693e-20, 6.0688836e-21, -5.842528e-22, -6.8412335e-23, 4.7409996e-24, -7.1601272e-26),
    2: (0.0, -1.9266855e-05, -6.8136315e-07, -5.1386769e-08, 1.5435168e-09, -1.8823117e-10, 1.2882017e-11, -5.8433378e-14, -9.246179e-14, 1.158616e-14, -1.3601845e-15, 2.3396195e-17, 4.6200395e-18, -9.16173e-19, 7.7555717e-20, -3.5245709e-22, -1.7353689e-22, 3.7488999e-24),
    16: (0.0, 1.1426426e-10, -5.7428082e-06, -5.197376e-08, 2.9635184e-07, -1.8237844e-08, -9.4716911e-09, 8.3598439e-10, 2.1406144e-10, -2.2603381e-11, -2.7933578e-12, 3.2181986e-13, 2.2872157e-14, -2.6332566e-15, -1.0554255e-16, 9.1228254e-18, 6.2511786e-19, -3.9051285e-20),
    17: (0.0, 2.1286361e-05, -1.1336064e-05, 3.2648953e-06, -7.1293049e-07, 1.0856552e-07, -4.7133356e-09, -1.9454358e-09, 3.3012812e-10, 1.34228e-12, -3.7812852e-12, 9.4470544e-14, 3.1663551e-14, -1.702131e-15, -9.4195383e-17, 6.028905e-18, 2.026655e-19, -1.217978e-20),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
