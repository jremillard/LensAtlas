"""US10401593B2/example-3: camera lens, 9 elements, 12.306 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.306 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.73454, 1.11, (1.59551, 39.24)),  # 1
    (9.64308, 2.04, None),
    (20.4845, 2.5, (1.56867, 58.27)),
    (8.19082, 8.77, None),
    (27.23557, 4.17, (1.8515, 40.78)),  # 5
    (-20.413, 1.01, (1.51742, 52.43)),
    (88.853, 9.45, None),
    (0.0, 1.37, None),  # 8: stop
    (20.26847, 3.34, (1.7725, 49.6)),
    (-108.91135, 1.18, None),  # 10
    (-126.4338, 1.0, (1.84666, 23.78)),
    (15.62501, 1.0, None),
    (0.0, 3.94, (1.618, 63.33)),
    (-8.985, 1.03, (1.90366, 31.31)),
    (-15.87346, 0.1, None),  # 15
    (31.12171, 2.88, (1.8515, 40.78)),
    (-76.58322, 13.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 3.014, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, -1.6263033e-20, 3.5305882e-05, 3.2705589e-05, -7.3658249e-06, -1.5872361e-06, 5.5719112e-07, 4.0471616e-08, -2.1871851e-08, -5.5704902e-10, 5.0481547e-10, 3.5594429e-12, -7.1360026e-12, 2.9234711e-16, 6.0895269e-14, -1.2400796e-16, -2.8838813e-16, 4.6235585e-19, 5.8223035e-19),
    4: (0.0, -1.110223e-17, -5.3210953e-04, 6.3786863e-04, -3.0356011e-04, 3.3124536e-05, 1.8304262e-05, -5.5971025e-06, -1.4426568e-07, 2.303363e-07, -1.3655257e-08, -4.6423062e-09, 4.6748243e-10, 5.0558942e-11, -6.5344225e-12, -2.8597951e-13, 4.3484212e-14, 6.6017355e-16, -1.1329876e-16),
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
