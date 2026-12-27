"""US10295780B2/example-2: telephoto lens, 16 elements, 81.88 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 81.88 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.2438, 4.84, (1.6968, 55.53)),  # 1
    (-137.6965, 0.2, None),
    (69.524, 4.53, (1.53775, 74.7)),
    (-151.9751, 0.9, None),
    (-87.6879, 1.25, (1.64769, 33.79)),  # 5
    (32.7899, 1.1, None),
    (29.5345, 5.68, (1.61881, 63.85)),
    (-134.857, 2.61, None),
    (-115.0114, 1.2, (1.58313, 59.46)),
    (24.103, 3.23, None),  # 10
    (-73.9229, 1.01, (1.7495, 35.33)),
    (31.6802, 3.68, (2.00069, 25.46)),
    (-244.8243, 18.96, None),
    (0.0, 21.53, None),  # 14: stop
    (137.208, 3.15, (1.43875, 94.66)),  # 15
    (-39.6269, 0.1, None),
    (38.2293, 3.73, (1.497, 81.54)),
    (-63.8847, 1.0, (1.84666, 23.78)),
    (-266.2967, 6.5, None),
    (-470.0791, 2.07, (1.95906, 17.47)),  # 20
    (-55.5537, 0.96, (1.7432, 49.34)),
    (29.1706, 2.2, None),
    (-181.5881, 0.94, (1.53775, 74.7)),
    (39.858, 3.6, None),
    (97.6627, 2.32, (1.7725, 49.6)),  # 25
    (-193.9481, 0.1, None),
    (34.6764, 4.8, (1.816, 46.62)),
    (-104.7593, 1.07, (1.92286, 18.9)),
    (110.7794, 27.73, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 30
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    7: (0.0, -4.0798216e-07, -7.8209541e-09, 7.7762349e-11, 3.6176441e-14, 3.2621964e-16, 4.446742e-18, -3.0154374e-20, -1.2405642e-22, 1.6990698e-24),
    8: (0.0, 1.999299e-06, -2.4236319e-09, 1.7868584e-11, 5.3856264e-13, -5.5318134e-17, -5.7273579e-18, -5.5983798e-20, 4.2849847e-22, 5.6681656e-25),
    9: (0.0, -3.9904281e-06, 3.1907018e-08, 1.4097739e-10, -3.4209857e-12, -1.3381521e-14, 4.2398535e-16, -9.6428247e-19, -1.1565781e-20, 4.6482568e-23),
    10: (0.0, -5.9625976e-06, -8.4879182e-09, 9.9835922e-10, -1.3381427e-11, 3.9216258e-14, 3.8370471e-16, -1.334068e-18, -8.4565741e-21, 2.0713639e-23),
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
