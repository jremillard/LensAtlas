"""US10935765B2/embodiment-3: miniature camera lens, 6 elements, 3.37 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.37 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.096, None),  # 1: stop
    (2.672, 0.225, (1.7095, 39.25)),
    (3.303, 0.043, None),
    (3.829, 0.497, (1.6937, 75)),
    (23.616, 0.04, None),  # 5
    (4.484, 0.248, (1.5388, 25)),
    (2.587, 0.19, None),
    (9.77, 0.384, (1.6922, 75)),
    (-6.139, 0.677, None),
    (-3.039, 0.274, (1.7123, 30.2)),  # 10
    (-8.985, 0.158, None),
    (1.424, 1.049, (1.562, 60.49)),
    (1.427021, 0.348, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.367, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.39726, -2.8806751e-02, 3.345639e-03, 4.112732e-03, 2.0465886e-02, -6.021953e-03, -1.5783526e-02, -2.3107079e-02),
    3: (8.9897, -8.852923e-03, -3.7903196e-02, 3.2494304e-02, -2.530024e-03, -2.2308312e-02, -1.1976885e-02, -9.834692e-03),
    4: (7.4799, 3.8677078e-02, -5.8913177e-02, -2.1025286e-02, 2.3864934e-02, -3.5696133e-02, 8.486555e-03, 2.1995096e-02),
    5: (-1312.4, -4.0188027e-02, -4.708845e-03, -1.2496616e-01, 7.9384796e-02, 1.4119574e-02, -1.8844443e-02, 8.46455e-03),
    6: (0.44295, -1.2855517e-01, 1.3499076e-02, -3.1979113e-02, -5.572974e-03, 9.6962429e-02, -3.5159967e-02, -6.423649e-03),
    7: (-12.14, -2.023773e-03, 4.678062e-02, -1.3478847e-01, 1.8052296e-01, -1.313646e-01, 3.8141606e-02, -4.178326e-03),
    8: (-66.369, 1.661282e-03, -2.015914e-02, 7.204521e-02, -5.3413025e-02, -2.46228e-03, 2.3195411e-02, -1.2134762e-02),
    9: (-11.583, 1.301498e-03, -7.2803563e-02, 1.2658732e-01, -9.6417208e-02, 4.3598027e-02, -5.925342e-03, 1.06688e-05),
    10: (-32.213, 1.8150628e-01, -3.1153234e-01, 3.9290446e-01, -4.3328959e-01, 3.0663291e-01, -1.1636927e-01, 1.6989767e-02),
    11: (-1654.2, -7.3061293e-02, 2.0952405e-01, -2.6357569e-01, 1.742055e-01, -6.5238063e-02, 1.27e-02, -9.88e-04),
    12: (-5.6524, -7.3061293e-02, 3.0802875e-02, -3.413025e-03, -5.76354e-06, 3.96e-05, 2.43e-06, -7.31e-07),
    13: (-2.9003, -1.3390373e-01, 1.5456441e-02, -2.679077e-03, 1.86992e-04, 3.49e-06, -5.77e-07, -1.61e-08),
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
