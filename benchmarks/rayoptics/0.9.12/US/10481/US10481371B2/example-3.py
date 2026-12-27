"""US10481371B2/example-3: wide-angle lens, 14 elements, 23.7 mm, f/4.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 23.7 / 4.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.5246, 1.9976, (1.70156, 56.42)),  # 1
    (20.3915, 2.625, None),
    (33.6472, 2.0499, (1.58313, 59.46)),
    (13.6706, 14.0026, None),
    (-27.8907, 1.2692, (1.83513, 24.33)),  # 5
    (22.3409, 7.3274, (1.92501, 35.5)),
    (-44.1947, 3.5369, None),
    (95.0079, 3.4796, (1.516, 52)),
    (62.2935, 2.7109, (1.94275, 20.01)),
    (-89.8872, 10.5044, None),  # 10
    (0.0, 6.9918, None),  # 11: stop
    (28.2211, 3.5112, (1.55103, 63.04)),
    (108.9573, 1.2468, (1.74252, 27.87)),
    (27.3292, 0.2088, None),
    (20.489, 9.6957, (1.497, 81.61)),  # 15
    (-24.6321, 2.3528, None),
    (-11.8517, 1.9959, (1.85135, 40.1)),
    (-16.4213, 0.2215, None),
    (9707.5669, 1.9969, (2.001, 29.13)),
    (25.393, 13.1231, (1.53775, 74.7)),  # 20
    (-51.0287, 1.9956, (1.92501, 18.75)),
    (-376.8073, 0.05, None),
    (154.1218, 8.1685, (1.92501, 20.47)),
    (-57.8417, 19.6332, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.035961, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0166841, 4.7032813e-04, 1.1030562e-05, -1.3996398e-06, 1.1051926e-07, -2.9695422e-08, 2.2785834e-09, 1.1013249e-11, -1.0984707e-11, 4.0978462e-13, 1.9913131e-14, 1.7535804e-15, -4.7963269e-16, 2.6019479e-17, -4.5187008e-19),
    4: (-1.59415027, 4.9324641e-04, 8.6614365e-05, -1.8514833e-06, -6.9292864e-08, 8.7060046e-09, 2.7558227e-09, -7.9577185e-10, 6.6805477e-11, 2.2920102e-12, -7.4107471e-13, 2.5994736e-14, 3.4557508e-15, -3.13762e-16, 7.3156192e-18),
    17: (-2.4422475, -6.6603502e-05, 7.4068969e-06, 4.1287968e-05, -1.8148227e-05, 4.6508626e-06, -6.0861441e-07, 8.1395338e-09, 9.509775e-09, -1.2652257e-09, 3.1128594e-11, 7.0949928e-12, -7.6829295e-13, 3.1992796e-14, -5.0905472e-16),
    18: (-3.3580472, -9.0728425e-05, 1.0575018e-04, -4.1354411e-06, 2.1297189e-06, -5.1330033e-07, 7.1622727e-08, -4.2798069e-09, -1.8965541e-10, 4.8796923e-11, -4.044462e-12, 3.6722351e-13, -3.967676e-14, 2.530123e-15, -6.2126073e-17),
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
