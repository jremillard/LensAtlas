"""US9146380B2/example-1: miniature camera lens, 7 elements, 9.57 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.57 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.318, 1.213, (1.5346, 56.1)),  # 1
    (-39.261, -0.025, None),
    (0.0, 0.116, None),  # 3: stop
    (33.984, 0.298, (1.6355, 24)),
    (6.127, 0.059, None),  # 5
    (10.639, 0.655, (1.5346, 56.1)),
    (-62.349, 0.949, None),
    (-3.442, 0.562, (1.6355, 24)),
    (-3.467, 0.098, None),
    (-42.006, 0.647, (1.6355, 24)),  # 10
    (13.772, 0.571, None),
    (9.539, 1.099, (1.5346, 56.1)),
    (6.64, 0.526, None),
    (12.045, 1.544, (1.5346, 56.1)),
    (4.642, 0.44, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.063, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.995e-03, -1.855e-04, -2.472e-04, -3.907e-06, -5.27e-07, 2.761e-07, -1.217e-09),
    2: (0.0, 1.174e-02, -1.391e-02, 5.212e-03, -9.563e-04, 7.839e-05, -2.213e-06, 5.641e-08),
    4: (0.0, 1.333e-02, -2.008e-02, 7.838e-03, -1.302e-03, 7.691e-05, 5.904e-07, -5.003e-07),
    5: (0.0, 6.851e-03, -1.313e-02, 3.616e-03, -2.531e-04, -2.37e-05, -1e-05, 1.564e-06),
    6: (0.0, 1.103e-02, -2.591e-03, 1.17e-03, -4.329e-05, -5.911e-06, 2.463e-06, -1.368e-06),
    7: (0.0, -1.065e-03, 2.211e-03, 8.593e-04, -4.613e-04, 7.895e-05, 7.22e-06, -5.043e-06),
    8: (0.0, -1.547e-02, 2.513e-03, -2.149e-05, -2.485e-04, -1.856e-05, 1.073e-07, 1.527e-06),
    9: (0.0, -6.92e-03, 1.871e-03, 8.894e-05, 1.388e-06, -2.97e-05, -1.02e-06, 2.309e-06),
    10: (0.0, -8.23e-03, -9.253e-04, -7.779e-06, 6.194e-06, -1.505e-06, 5.207e-07, -3.481e-08),
    11: (0.0, -1.02e-02, -6.061e-04, 1.202e-04, 1.683e-06, 1.154e-07, -4.525e-08, 7.646e-11),
    12: (0.0, -1.374e-02, -3.962e-04, -3.784e-05, -2.372e-06, 1.515e-07, 2.223e-08, -2.404e-09),
    13: (0.0, -1.172e-02, 2.665e-05, 2.272e-05, -1.026e-06, -5.26e-09, 1.463e-09, -2.585e-11),
    14: (0.0, -2.216e-02, 1.317e-03, -2.194e-05, -2.47e-07, 6.753e-10, 1.105e-10, 1.524e-11),
    15: (-15.51, -9.918e-03, 3.875e-04, -1.268e-05, 1.234e-07, 9.762e-09, -5.202e-10, 6.871e-12),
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
