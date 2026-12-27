"""US12019223B2/example-3: wide-angle lens, 19 elements, -1 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = -1 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.5341, 0.5972, (1.58313, 59.46)),  # 1
    (2.8027, 2.3214, None),
    (11.3237, 0.4264, (1.804, 46.58)),
    (2.1599, 1.6802, None),
    (-2.7245, 1.5025, (1.60311, 60.64)),  # 5
    (-3.5451, 0.0051, None),
    (5.3883, 0.5966, (1.83481, 42.72)),
    (-793.2892, 1.5071, None),
    (-2.8089, 1.3992, (1.8, 29.84)),
    (-3.6006, 1.1288, None),  # 10
    (10.4608, 1.4124, (1.59282, 68.62)),
    (-3.1453, 0.1936, (1.71736, 29.52)),
    (-5.4261, 0.7023, None),
    (5.8797, 1.5715, (1.497, 81.61)),
    (-3.3228, 0.1902, (1.80518, 25.46)),  # 15
    (7.84, 2.2877, None),
    (7.0627, 1.22, (1.58313, 59.46)),
    (-5.631, 3.6208, None),
    (4.8027, 1.0728, (1.84666, 23.78)),
    (15.3423, 2.1318, None),  # 20
    (-5.1283, 0.9577, (1.51742, 52.43)),
    (6.636, 0.7944, None),
    (-80.2773, 0.8284, (1.8, 29.84)),
    (-6.5675, 2.925, None),
    (6.6107, 1.0225, (1.59282, 68.62)),  # 25
    (-14.3055, 3.7544, None),
    (0.0, 0.5019, None),  # 27: stop
    (2.8482, 0.1521, (1.51742, 52.43)),
    (2.3826, 0.8867, None),
    (-2.2616, 0.1453, (1.84666, 23.78)),  # 30
    (15.241, 0.7502, (1.59282, 68.62)),
    (-3.4929, 0.0049, None),
    (84.7093, 0.83, (1.59282, 68.62)),
    (-3.7833, 2.6338, None),
    (10.1154, 0.8983, (1.89286, 20.36)),  # 35
    (-20.1689, 3.0713, None),
    (0.0, 4.2658, (1.51633, 64.14)),
    (0.0, 0.0027, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1.00000762987, 1.45528522e-02, 7.71878026e-04, -9.34295098e-04, 1.03352289e-04, 1.54271141e-05, -2.72924766e-06, 2.70844544e-08, 3.52166938e-08, -3.70029058e-09, -2.74795466e-10, 1.37169643e-11, -5.25704973e-12, 1.27601696e-12, 3.55604225e-13),
    2: (-1.450211776, 3.31761059e-02, -2.54782717e-02, 3.18914598e-02, -2.45305383e-02, 1.33484956e-02, -5.19201669e-03, 1.45117474e-03, -2.97939276e-04, 4.50197003e-05, -4.80144694e-06, 3.75865268e-07, -1.79165936e-08, 1.8230865e-10, -3.60177701e-10),
    17: (-0.538125342, -6.99253997e-03, 1.0416983e-02, -6.31224549e-03, 3.46931526e-03, -3.78428599e-03, 2.45175777e-03, -7.67949673e-04, 6.29630174e-05, 1.6040967e-05, 4.65681099e-06, -4.79058121e-06, 1.10328635e-06, -9.64617926e-08, 1.93108926e-09),
    18: (-14.525203, -1.42198197e-02, 1.59684585e-02, -2.95889409e-03, -2.21595129e-03, 1.18999835e-03, -3.69946897e-04, 1.15769453e-04, -2.27571703e-05, 3.67481869e-07, 5.8931744e-08, 2.26529118e-07, -6.94965844e-08, 7.89814479e-09, -5.73561631e-10),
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
