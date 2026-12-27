"""US9835833B2/example-3: wide-angle lens, 13 elements, 12.37 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 12.37 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.7143, 2.5, (1.754999, 52.32)),  # 1
    (16.1037, 9.0, None),
    (31.0923, 2.2, (1.517598, 63.5)),
    (13.8073, 5.26, None),
    (-134.5897, 8.01, (1.804, 46.58)),  # 5
    (-25.215, 2.0, (1.622992, 58.16)),
    (-145.5613, 0.2, None),
    (18.3105, 1.5, (1.58913, 61.14)),
    (10.6071, 4.37, None),
    (22.42, 7.12, (1.903658, 31.32)),  # 10
    (-10.2041, 1.03, (1.8, 29.84)),
    (44.1983, 1.75, None),
    (0.0, 3.5, None),  # 13: stop
    (62.7009, 2.01, (1.749505, 35.33)),
    (11.6327, 7.0, (1.496999, 81.54)),  # 15
    (-33.153, 2.5, None),
    (34.9917, 7.0, (1.592824, 68.63)),
    (-19.5901, 4.54, None),
    (-29.6198, 2.5, (1.8061, 40.4)),
    (-35.3608, 1.5, None),  # 20
    (-536.176, 1.51, (1.903658, 31.32)),
    (27.7775, 5.0, (1.496999, 81.54)),
    (-67.4928, 11.11, None),
    (0.0, 1.22, (1.516798, 64.2)),
    (0.0, 1.005171, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-0.39915353, -1.1693557e-04, 1.2394327e-04, -4.0718928e-05, 1.1208848e-05, -1.7227065e-06, 1.2143775e-07, 1.2268516e-10, -7.0223067e-11, -7.2344725e-11, 1.3194709e-12, 8.4996329e-13, 1.2180683e-15, -1.007053e-14, 4.0232003e-16, 2.2830536e-17, -3.3523161e-19, -1.2653441e-19, 4.5316098e-21),
    19: (-0.93103824, 5.0277633e-04, -1.3932002e-04, -1.4374781e-05, 1.9281589e-05, -6.0502942e-06, 1.3637186e-06, -2.7271848e-07, 3.6446851e-08, -1.5185382e-09, -1.3419985e-10, -1.1449942e-11, 3.9571552e-12, 1.5637021e-13, -6.5260686e-14, 1.5199458e-15, 4.2204787e-16, -3.3053044e-17, 7.3141862e-19),
    20: (0.6993082, 5.8153836e-04, -1.4179526e-04, 1.0401592e-05, 1.0057238e-05, -2.5051159e-06, 1.4854913e-07, 7.1255346e-09, 2.2722285e-09, -5.2736374e-10, -8.3137171e-12, 5.842632e-12, -3.4409453e-13, 4.0684691e-14, -4.6741318e-15, -1.4194107e-16, 5.0748872e-17, -2.6611733e-18, 3.9831975e-20),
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
