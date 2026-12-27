"""US10168511B2/example-2: wide-angle lens, 9 elements, 2.426 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.426 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.82011, 1.036, (1.72903, 54.04)),  # 1
    (3.52114, 3.606, None),
    (-8.89167, 0.676, (1.59282, 68.62)),
    (4.00613, 1.014, None),
    (6.77182, 2.254, (1.7725, 49.6)),  # 5
    (-8.41545, 2.505, None),
    (0.0, 0.225, None),  # 7: stop
    (9.53269, 1.02, (1.59201, 67.02)),
    (-5.17381, 0.225, None),
    (-7.86955, 0.563, (1.804, 46.58)),  # 10
    (3.67163, 2.073, (1.497, 81.54)),
    (-4.92777, 0.225, None),
    (6.66125, 2.023, (1.4971, 81.56)),
    (-3.65311, 0.225, None),
    (-5.20957, 0.563, (1.804, 46.58)),  # 15
    (5.03328, 2.073, (1.497, 81.54)),
    (-6.78211, 3.359, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.0, 0.0, 9.3673939e-03, -7.3496643e-04, -6.0120115e-04, 7.761728e-05, 1.7215196e-05, -3.0246227e-06, -1.4471824e-07, 4.0978013e-08, -1.2252258e-09),
    2: (-6.0, 1.2235998e-03, 2.597553e-02, 4.5268034e-03, -6.3188633e-03, 1.436146e-04, 2.1628206e-03, -8.4580184e-04, -7.4333243e-05, 9.3817075e-05, -1.3417545e-05),
    8: (0.0, 1.4190815e-17, -5.2241993e-03, -6.2864462e-03, 6.0054301e-03, -3.7007447e-03, -3.7481668e-04, 2.3416744e-03, -2.3902386e-03, 1.1400636e-03, -2.3160584e-04),
    9: (0.0, -2.3959874e-17, -6.3141649e-03, 9.3254469e-04, -3.5897989e-03, 1.2613214e-03, 3.3640751e-03, -4.5547464e-03, 1.9861913e-03, -2.4642376e-04, -3.355014e-05),
    13: (0.0, 0.0, -6.654982e-03, 6.7917107e-03, -4.0881272e-03, -1.071124e-03, 2.3034824e-03, -7.37103e-04, -1.4715524e-04, 1.223979e-04, -1.8401055e-05),
    14: (0.0, -2.2166974e-17, -2.1295448e-03, 5.774647e-03, -9.1655077e-04, -4.2006387e-03, 3.2025322e-03, -2.8048831e-04, -5.3997964e-04, 2.2325946e-04, -2.7235253e-05),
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
