"""US9285568B2/example-8: miniature camera lens, 6 elements, 3.907 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.907 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.961, 0.798, (1.5346, 56.27)),  # 1: stop
    (-17.033, 0.05, None),
    (-5.344, 0.461, (1.5346, 56.27)),
    (-2.421, 0.05, None),
    (20.293, 0.2, (1.6504, 21.54)),  # 5
    (2.578, 0.387, None),
    (-3.01, 0.346, (1.6504, 21.54)),
    (-4.812, 0.05, None),
    (2.229, 0.409, (1.5752, 34.33)),
    (5.165, 0.829, None),  # 10
    (1.869, 0.4, (1.5346, 56.27)),
    (0.991, 0.23, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-3.07412, 0.0, 2.78623e-02, 0.0, -2.99634e-02, 0.0, 2.3411e-03, 0.0, -1.55659e-02, 0.0, 0.0, 0.0, 0.0),
    2: (30.0, 0.0, -3.18579e-02, 0.0, -4.82379e-02, 0.0, 3.4581e-02, 0.0, -1.59098e-02, 0.0, 0.0, 0.0, 0.0),
    3: (-17.2893, -4.71313e-04, 5.51813e-02, -3.55831e-03, -1.68732e-02, 7.63268e-03, 4.02956e-02, 3.23932e-03, -1.5688e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-23.4946, 4.84471e-03, -2.49136e-03, -2.72157e-03, 3.618e-02, 1.50566e-03, 3.9279e-05, 2.28534e-03, -2.2904e-02, 9.74348e-04, 9.41249e-03, 0.0, 0.0),
    5: (-30.0, -1.30462e-02, -1.15435e-01, 4.2223e-03, -6.91408e-03, 5.17068e-03, 3.49431e-02, 5.53634e-04, -1.26437e-02, -2.72915e-04, 5.15961e-03, 0.0, 0.0),
    6: (-27.3135, -2.34851e-02, -7.73453e-03, -1.29453e-02, -3.35011e-02, 7.78275e-03, 4.35559e-02, 1.49355e-03, -7.44626e-03, -2.89203e-03, 8.90203e-03, 0.0, 0.0),
    7: (-30.0, 0.0, -1.36449e-02, 0.0, 1.25575e-02, 0.0, -2.28422e-02, 0.0, 3.4547e-02, 0.0, -1.12678e-02, 0.0, 0.0),
    8: (7.00982, 0.0, -3.88991e-02, 0.0, 3.83924e-02, 0.0, 1.0944e-02, 0.0, 3.26483e-03, 0.0, -3.13308e-03, 0.0, 0.0),
    9: (-10.2345, 0.0, -6.2536e-02, 0.0, 2.63327e-02, 0.0, -7.13853e-03, 0.0, 2.17769e-03, 0.0, -6.14295e-04, 0.0, 0.0),
    10: (-5.26677, 0.0, -3.06152e-02, 0.0, -9.7054e-03, 0.0, 9.07751e-03, 0.0, -2.14891e-03, 0.0, 7.0196e-05, 0.0, 0.0),
    11: (-13.9634, -3.47128e-02, -2.08621e-01, 1.18492e-02, 3.9756e-02, -2.61685e-03, 2.74675e-03, 5.25255e-04, -3.04173e-03, 2.37148e-04, 5.25793e-04, -4.9279e-05, -2.1889e-05),
    12: (-4.39914, -9.41034e-02, -2.94068e-02, -7.7799e-03, 2.342e-02, -3.27941e-04, -5.64949e-03, -2.07902e-04, 9.85283e-04, -1.3186e-05, -7.3238e-05, 8.455e-06, -1.9e-06),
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
