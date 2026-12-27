"""US9778446B2/example-3: wide-angle lens, 9 elements, 3.67 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.4367, 0.7, (1.754999, 52.32)),  # 1
    (7.0269, 2.8, None),
    (48.7918, 0.3, (1.882023, 37.22)),
    (6.882, 1.5, None),
    (10.0, 1.7, (1.95906, 17.47)),  # 5
    (21.4174, 15.803, None),
    (0.0, 0.4, None),  # 7: stop
    (6.0951, 2.2, (1.7433, 49.33)),
    (35.7143, 0.1, None),
    (17.701, 1.81, (1.592824, 68.63)),  # 10
    (-22.3709, 0.4, (1.72825, 28.46)),
    (6.2265, 0.6, None),
    (5.5555, 1.7, (1.497103, 81.56)),
    (-136.0065, 0.25, None),
    (450.0996, 1.0, (1.820798, 42.71)),  # 15
    (13.8798, 2.622, None),
    (37.1149, 1.993, (1.693501, 53.21)),
    (-11.7781, 4.864, None),
    (0.0, 0.8, (1.516798, 64.2)),
    (0.0, 0.501331, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 3.5066958e-04, 1.9359941e-04, 4.9050107e-05, -2.5325866e-05, 2.7931493e-06, -7.0110841e-08, 7.1526164e-09, -1.0803832e-08, 2.8175603e-09, -2.1586886e-10),
    4: (0.0, 3.4858892e-04, -1.3011271e-04, 1.5084801e-04, -8.8857996e-05, 1.5260193e-05, 9.6842105e-07, -6.1879153e-07, -6.356632e-08, 3.7592144e-08, -3.262588e-09),
    8: (0.0, 0.0, -8.5929041e-05, 0.0, -4.5645412e-06, 0.0, 1.1593868e-06, 0.0, -1.7453734e-07, 0.0, 1.1000262e-08),
    13: (0.0, 0.0, -5.370597e-04, 0.0, 6.2961265e-06, 0.0, -1.1723697e-05, 0.0, 1.1464639e-06, 0.0, -1.6790893e-07),
    14: (0.0, 0.0, 1.6539674e-03, 0.0, 4.8875406e-05, 0.0, -6.8491919e-06, 0.0, 7.9375254e-07, 0.0, -1.6508704e-07),
    15: (0.0, 0.0, 3.3863863e-04, 0.0, -2.85961e-05, 0.0, 2.3977615e-06, 0.0, 4.0344562e-08, 0.0, -1.7574828e-08),
    16: (0.0, 0.0, 8.4888994e-04, 0.0, -3.9881402e-05, 0.0, 3.960845e-06, 0.0, -8.3558175e-08, 0.0, -1.1836637e-08),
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
