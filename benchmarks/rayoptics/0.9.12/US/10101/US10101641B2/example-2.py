"""US10101641B2/example-2: wide-angle lens, 19 elements, -4.87 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = -4.87 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.5802, 3.0043, (1.58313, 59.46)),  # 1: stop
    (12.3786, 15.4784, None),
    (507.29, 2.1459, (1.744, 44.79)),
    (12.9869, 14.3243, None),
    (-15.301, 8.5845, (1.8515, 40.78)),  # 5
    (-21.0742, 0.2575, None),
    (31.8504, 4.8775, (1.8515, 40.78)),
    (-81.5108, 8.8838, None),
    (-23.2547, 7.3793, (1.64769, 33.79)),
    (-67.1387, 0.4262, None),  # 10
    (-165.7439, 5.4634, (1.497, 81.61)),
    (-13.4214, 0.932, (1.56732, 42.82)),
    (-20.8682, 1.5089, None),
    (36.6796, 7.0167, (1.497, 81.61)),
    (-17.7412, 1.0021, (1.84666, 23.78)),  # 15
    (833.0951, 23.3711, None),
    (68.6043, 6.2918, (1.58313, 59.46)),
    (-27.4933, 35.613, None),
    (70.8919, 6.4257, (1.84666, 23.78)),
    (-131.499, 48.716, None),  # 20
    (-49.7914, 0.9352, (1.51633, 64.14)),
    (71.2349, 0.6338, None),
    (326.5847, 1.8753, (1.84666, 23.78)),
    (-78.8062, 11.387, None),
    (25.2894, 3.5334, (1.59522, 67.73)),  # 25
    (-199.8327, 5.8321, None),
    (14.7794, 2.4604, (1.53172, 48.84)),
    (11.7195, 8.2505, None),
    (-15.4939, 0.7873, (1.84666, 23.78)),
    (62.5818, 5.7561, (1.497, 81.61)),  # 30
    (-21.2039, 0.025, None),
    (62.5352, 4.6047, (1.497, 81.61)),
    (-28.4246, 14.1231, None),
    (46.1305, 4.2014, (1.89286, 20.36)),
    (-311.3375, 15.4506, None),  # 35
    (0.0, 21.4592, (1.51633, 64.14)),
    (0.0, -0.015506, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1.00000168176, 5.38680509e-05, 1.80103419e-05, -1.43126166e-06, 2.85483299e-08, 8.50659556e-10, -3.53627008e-11, 7.92523988e-14, 1.94947299e-14, -2.83282854e-16, -5.06046815e-18, 1.03163644e-19, -5.0234979e-21, 3.85356583e-23, 5.91469675e-24),
    2: (-1.123323305, 7.739679e-04, -1.93634763e-04, 5.10201098e-05, -7.66400884e-06, 8.21651063e-07, -6.38133075e-08, 3.55356724e-09, -1.43779627e-10, 4.35728573e-12, -9.31997185e-14, 1.32350621e-15, -2.02133678e-17, -3.65242046e-19, 2.00267739e-20),
    17: (-15.9999937, -2.82676642e-04, 7.84311318e-05, -8.69897276e-06, 1.09555597e-06, -2.3365134e-07, 3.00197548e-08, -1.87398554e-09, 3.04303353e-11, 1.53298945e-12, 8.94847802e-14, -1.82349008e-14, 8.31005763e-16, -1.46593312e-17, 7.3411742e-20),
    18: (-2.10861776, -4.11006138e-04, 1.08786108e-04, -3.29483081e-06, -6.55013227e-07, 7.38911402e-08, -4.55402877e-09, 2.77830986e-10, -1.13089943e-11, 2.0460494e-14, 6.99647396e-16, 8.87223273e-16, -5.00308454e-17, 1.31688245e-18, -1.82682511e-20),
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
