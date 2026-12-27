"""US10330893B2/example-6: miniature camera lens, 6 elements, 4.83 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.83 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.942, 0.827, (1.5346, 56.1)),  # 1: stop
    (24.93, 0.031, None),
    (-97.261, 0.237, (1.6355, 23.9)),
    (3.323, 0.183, None),
    (2.804, 0.488, (1.5346, 56.1)),  # 5
    (13.741, 0.419, None),
    (-2.739, 0.449, (1.5346, 56.1)),
    (-3.05, 0.327, None),
    (3.703, 0.975, (1.5346, 56.1)),
    (3.148, 0.318, None),  # 10
    (8.798, 0.617, (1.5346, 56.1)),
    (3.35, 0.15, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.593, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.785e-03, 1.314e-02, -2.182e-02, 7.155e-03, 3.957e-03, -3.531e-03, 2.974e-05),
    2: (0.0, 1.698e-01, -5.006e-01, 5.799e-01, -3.652e-01, 1.017e-01, 1.781e-03, -5.235e-03),
    3: (0.0, 1.64e-01, -4.852e-01, 6.09e-01, -3.537e-01, 5.157e-02, 3.53e-02, -1.201e-02),
    4: (0.0, 1.296e-03, -9.417e-02, 1.695e-01, -8.623e-02, -8.25e-03, 2.093e-02, -4.618e-03),
    5: (0.0, -3.064e-02, -6.295e-02, 6.893e-02, -7.79e-02, 4.864e-02, -1.52e-02, 3.231e-03),
    6: (0.0, 8.027e-03, -1.072e-02, -3.107e-02, 1.538e-02, -1.135e-03, -1.92e-04, 8.638e-04),
    7: (0.0, -2.903e-02, 4.064e-02, -2.03e-02, 1.767e-03, 1.253e-03, 2.597e-03, -1.248e-03),
    8: (0.0, -1.262e-01, 1.138e-01, -6.269e-02, 2.26e-02, 2.547e-04, -2.424e-03, 3.628e-04),
    9: (0.0, -1.578e-01, 6.936e-02, -3.62e-02, 1.02e-02, 6.744e-04, -1.511e-03, 2.836e-04),
    10: (0.0, -6.6e-02, 4.586e-03, 1.456e-04, -1.41e-04, 2.003e-05, 4.075e-07, -1.474e-07),
    11: (0.0, -8.132e-02, 1.361e-02, -1.045e-04, -1.114e-04, 2.563e-07, 8.275e-07, -2.883e-08),
    12: (0.0, -8.36e-02, 1.569e-02, -1.399e-03, 9.769e-06, 4.721e-06, -1.804e-08, -1.632e-08),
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
