"""US12287457B2/example-11: camera lens, 18 elements, 32.024 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 32.024 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-151.19402, 2.0, (1.58913, 61.13)),  # 1
    (37.53623, 11.449, None),
    (-75.73247, 1.86, (1.85896, 22.73)),
    (134.29951, 8.009, (1.883, 39.22)),
    (-108.41655, 0.213, None),  # 5
    (77.2835, 6.218, (1.98613, 16.48)),
    (-6547.91108, 2.0, None),
    (-206.55417, 5.458, (1.883, 39.22)),
    (-63.36178, 1.61, (1.60342, 38.03)),
    (108.74912, 1.646, None),  # 10
    (241.12138, 13.58, (1.62041, 60.29)),
    (-34.85264, 2.01, (1.5927, 35.31)),
    (-146.01224, 0.1, None),
    (223.84497, 3.027, (1.62041, 60.29)),
    (-4817.49702, 0.1, None),  # 15
    (89.62817, 3.361, (1.62041, 60.29)),
    (184.74945, 0.1, None),
    (72.49645, 3.355, (1.63854, 55.38)),
    (126.49572, 0.0, None),
    (34.03799, 15.012, (1.755, 52.32)),  # 20
    (-55.54254, 2.8, (1.7552, 27.51)),
    (24.62367, 7.066, None),
    (0.0, 10.669, None),  # 23: stop
    (-13.60688, 1.7, (1.68948, 31.02)),
    (-19.41617, 0.1, None),  # 25
    (156.78052, 5.0, (1.8707, 40.73)),
    (-31.38198, 1.22, (1.69895, 30.13)),
    (120.18287, 6.475, (1.883, 39.22)),
    (-30.69544, 1.5, None),
    (-125.00563, 1.3, (1.48749, 70.24)),  # 30
    (0.0, 11.016, None),
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 1.31, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.124, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    24: (0.0, 1.6825325e-04, -2.1723456e-06, 9.2098668e-08, -2.2915037e-09, 3.4849647e-11, -3.2818181e-13, 1.870182e-15, -5.8954769e-18, 7.8960041e-21),
    25: (0.0, 1.4660302e-04, -9.5411287e-07, 1.4478108e-08, 1.1584303e-10, -8.2608047e-12, 1.3302562e-13, -1.0460595e-15, 4.1491271e-18, -6.6428045e-21),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
