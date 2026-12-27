"""US10914922B2/embodiment-1: miniature camera lens, 6 elements, 4.293 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.293 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.017, 0.49, (1.5891, 61.25)),
    (77.72, 0.04, None),
    (6.328, 0.23, (1.6613, 20.37)),
    (3.101, 0.327, None),  # 5
    (-4.906, 0.23, (1.6713, 19.24)),
    (-8.412, 0.171, None),
    (706.742, 0.576, (1.5352, 56.09)),
    (-9.63, 0.642, None),
    (-13.89, 0.494, (1.713, 53.85)),  # 10
    (-2.278, 0.817, None),
    (-1.786, 0.31, (1.5352, 56.09)),
    (6.581, 0.215, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.6485e-04, 1.2384e-02, -2.1572e-02, 8.1881e-03, 7.8808e-03, -5.138e-03, 0.0),
    3: (0.0, 4.3497e-02, -3.8431e-02, 1.2197e-02, 1.1341e-02, 5.8752e-03, -5.1949e-03, -2.2164e-03),
    4: (7.8114, 6.1964e-03, -2.7454e-02, 1.8396e-02, 1.555e-02, -3.7758e-04, -3.7194e-03, -2.282e-03),
    5: (0.0, -5.6317e-02, -2.4608e-03, -7.825e-03, 2.2413e-04, 7.6164e-03, 5.0002e-03, -5.1357e-03),
    6: (15.053, -3.9858e-02, 5.0899e-02, -1.3155e-02, -1.8241e-03, 7.0917e-04, 1.2959e-03, 2.581e-03),
    7: (29.477, -2.6513e-02, 8.705e-02, 1.3232e-02, -1.3843e-02, 1.285e-04, -6.2033e-03, 3.9355e-03),
    8: (0.0, -8.153e-02, 4.467e-02, -3.8289e-03, -1.3565e-03, 4.684e-04, -1.6851e-04, -1.7864e-04),
    9: (0.0, -6.4166e-02, -1.9638e-03, -3.7137e-03, 3.2562e-03, -7.6447e-04, -2.9354e-05, 1.0106e-04),
    10: (0.0, -7.5809e-03, 3.5328e-04, -2.6072e-03, 2.2727e-04, 3.8338e-05, -2.4079e-07, 5.46e-08),
    11: (-0.34162, 3.3299e-02, 3.4036e-03, -1.8631e-03, 2.622e-04, -1.2218e-06, -9.9478e-07, -1.244e-07),
    12: (-4.2372, -3.299e-02, 7.1189e-03, 3.7501e-05, -7.0033e-05, -5.2882e-06, 1.4834e-06, -6.4864e-08),
    13: (3.3199, -3.065e-02, 3.289e-03, -2.3501e-04, 5.7607e-06, -4.9448e-06, 8.083e-07, -3.9449e-08),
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
