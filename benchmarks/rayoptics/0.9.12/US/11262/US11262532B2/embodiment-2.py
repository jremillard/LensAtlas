"""US11262532B2/embodiment-2: miniature camera lens, 6 elements, 3.618 mm, f/1.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.618 / 1.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.404, None),  # 1: stop
    (1.678, 0.679, (1.5467, 55.82)),
    (3.363, 0.295, None),
    (3.789, 0.23, (1.6686, 20.53)),
    (2.481, 0.075, None),  # 5
    (19.37, 0.553, (1.5467, 55.82)),
    (-5.721, 0.138, None),
    (3.117, 0.2, (1.6422, 23.83)),
    (3.169, 0.211, None),
    (1044.423, 0.767, (1.5467, 55.82)),  # 10
    (-1.283, 0.288, None),
    (-11.786, 0.302, (1.5375, 56.12)),
    (1.101, 0.47, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.417, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.053805, 7.3359e-03, 1.2156e-04, -3.3667e-02, 1.7628e-01, -2.7674e-01, 1.9819e-01, -5.0706e-02),
    3: (7.0106, -5.8154e-02, 1.9815e-01, -1.0552e+00, 3.0002e+00, -4.575e+00, 3.535e+00, -1.0583e+00),
    4: (3.6314, -2.3169e-01, 1.2441e-02, -2.8839e-01, 1.0707e+00, -1.6871e+00, 1.2928e+00, -3.7522e-01),
    5: (-20.799, 4.5584e-02, -3.6132e-01, 7.2199e-01, -1.107e+00, 9.7373e-01, -3.1858e-01, -1.4959e-02),
    6: (98.995, 1.1115e-01, -3.7351e-01, 1.1794e+00, -2.4801e+00, 2.6545e+00, -1.3273e+00, 2.4614e-01),
    7: (5.8405, -1.7822e-01, 1.1541e-01, 7.0161e-02, -3.4188e-01, 4.2875e-01, -2.625e-01, 6.8752e-02),
    8: (-99.0, -1.0006e-01, -5.9895e-01, 1.4858e+00, -1.9364e+00, 1.4484e+00, -5.6338e-01, 8.7108e-02),
    9: (-66.678, -7.7693e-02, -4.133e-01, 8.7706e-01, -1.0053e+00, 6.5704e-01, -2.2219e-01, 3.0265e-02),
    10: (-39.537, -2.8546e-02, -6.8146e-02, 8.9008e-02, -7.7927e-02, 3.1295e-02, -4.1627e-03, -1.8745e-04),
    11: (-1.7104, 1.0925e-01, -1.5571e-01, 1.253e-01, -5.0929e-02, 3.1633e-03, 3.9246e-03, -7.5083e-04),
    12: (21.678, -4.2478e-01, 4.6457e-01, -5.0779e-01, 4.5275e-01, -2.9354e-01, 1.3267e-01, -3.997e-02),
    13: (-6.7533, -1.9844e-01, 1.7662e-01, -1.1765e-01, 5.4413e-02, -1.7129e-02, 3.5673e-03, -4.6878e-04),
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
