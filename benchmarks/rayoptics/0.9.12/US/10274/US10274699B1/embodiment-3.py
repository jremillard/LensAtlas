"""US10274699B1/embodiment-3: miniature camera lens, 6 elements, 3.964 mm, f/5.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.964 / 5.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.674, None),  # 1: stop
    (2.713, 0.489, (1.4181, 42.98)),
    (3.103, 0.073, None),
    (2.271, 0.438, (1.73956, 70)),
    (4.259, 0.355, None),  # 5
    (-67.379, 0.372, (1.66766, 29.35)),
    (-29.895, 0.175, None),
    (-2.813, 0.746, (1.544301, 70)),
    (-1.67, 0.112, None),
    (-4.582, 0.417, (1.58831, 25)),  # 10
    (-6.023, 0.273, None),
    (2.114, 0.737, (1.708438, 28.13)),
    (1.354877, 0.646, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.6199223, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.3688e-01, -1.624565e-02),
    3: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -7.5512e+00, -9.3713016e-02),
    4: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -4.7963e+00, -8.647208e-03),
    5: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.3053e+01, -4.7617121e-02),
    6: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 3.4288e+03, -8.1438022e-02),
    7: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -7.0283e+02, -2.8493153e-02),
    8: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.3304e+00, 1.6041246e-02),
    9: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.4246e-01, -2.329388e-03),
    10: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.1022e+01, 7.7618494e-02),
    11: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.1387e+01, -1.0125734e-01),
    12: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.4702e+01, -1.0125734e-01),
    13: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -8.553e+00, -1.3638453e-01),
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
