"""US9285568B2/example-9: miniature camera lens, 6 elements, 3.907 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.907 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.998, 0.603, (1.5346, 56.27)),  # 1: stop
    (3.9, 0.04, None),
    (4.21, 0.758, (1.5346, 56.27)),
    (-2.615, 0.04, None),
    (-39.717, 0.2, (1.6504, 21.54)),  # 5
    (2.545, 0.343, None),
    (-3.018, 0.282, (1.6504, 21.54)),
    (-5.098, 0.04, None),
    (2.443, 0.4, (1.6188, 25.2)),
    (8.458, 0.881, None),  # 10
    (2.075, 0.4, (1.5347, 56.16)),
    (1.02, 0.223, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-3.60842, 0.0, 2.27669e-02, 0.0, -3.28536e-02, 0.0, 2.5441e-03, 0.0, -1.06835e-02, 0.0, 0.0, 0.0, 0.0),
    2: (-27.072, 0.0, -1.78664e-02, 0.0, -6.85776e-02, 0.0, 3.65435e-02, 0.0, -1.4636e-02, 0.0, 0.0, 0.0, 0.0),
    3: (-30.0, -3.98344e-03, 4.39532e-02, -8.1492e-03, -1.76657e-02, 4.50752e-03, 3.77037e-02, 2.35284e-03, -1.42607e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-27.9479, 3.13641e-03, -1.66769e-02, -2.23369e-03, 3.88158e-02, 5.07455e-03, 2.21073e-03, 3.05384e-03, -2.30393e-02, 6.73082e-04, 9.21632e-03, 0.0, 0.0),
    5: (11.7958, -8.63858e-03, -9.62561e-02, 7.10826e-03, -7.842e-03, 2.48456e-03, 3.34087e-02, 4.27737e-04, -1.22063e-02, 2.58723e-04, 5.6975e-03, 0.0, 0.0),
    6: (-26.2295, -2.22068e-02, -3.07255e-03, -1.88462e-02, -4.63634e-02, 7.24533e-04, 4.1631e-02, 1.95228e-03, -6.26068e-03, -1.70829e-03, 1.01274e-02, 0.0, 0.0),
    7: (-30.0, 0.0, 1.39271e-02, 0.0, -1.22732e-02, 0.0, -2.56849e-02, 0.0, 3.9106e-02, 0.0, -1.15841e-02, 0.0, 0.0),
    8: (-0.20456, 0.0, -1.78212e-02, 0.0, 3.88557e-02, 0.0, 6.97329e-03, 0.0, 9.9355e-04, 0.0, -2.4621e-03, 0.0, 0.0),
    9: (-15.1945, 0.0, -2.62604e-02, 0.0, 2.1025e-02, 0.0, -9.31557e-03, 0.0, 2.44939e-03, 0.0, -5.43074e-04, 0.0, 0.0),
    10: (17.9517, 0.0, -1.36441e-02, 0.0, -8.56263e-03, 0.0, 7.43828e-03, 0.0, -2.32002e-03, 0.0, 1.1674e-04, 0.0, 0.0),
    11: (-15.0284, -4.586e-02, -2.02028e-01, 1.3109e-02, 4.03539e-02, -2.77523e-03, 2.37742e-03, 4.7995e-04, -3.07502e-03, 2.34082e-04, 5.21663e-04, -3.98212e-05, -1.98512e-05),
    12: (-4.0929, -1.18433e-01, -1.49776e-02, -1.84077e-03, 1.76797e-02, -4.82281e-04, -5.41747e-03, -9.54777e-05, 1.00052e-03, -1.85748e-05, -7.28774e-05, 6.30402e-06, -1.94819e-06),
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
