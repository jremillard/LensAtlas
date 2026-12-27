"""US10222516B2/embodiment-8: miniature camera lens, 5 elements, 3.17 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.17 / 2.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.201, None),  # 1: stop
    (1.126, 0.424, (1.544, 56)),
    (4.933, 0.056, None),
    (-8.762, 0.232, (1.66, 20.4)),
    (19.192, 0.309, None),  # 5
    (-7.618, 0.303, (1.544, 56)),
    (-78.511, 0.354, None),
    (3.304, 0.459, (1.534, 45.3)),
    (-3.2, 0.472, None),
    (-2.868, 0.32, (1.544, 56)),  # 10
    (1.951, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.317189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.4877, 2.6592e-01, -6.7165e-02, -4.3283e-01, 8.7853e-01, -1.8386e+00, 0.0, 0.0),
    3: (-16.277, -2.4679e-01, -5.2422e-01, 2.8278e+00, -5.7696e+00, 3.7863e+00, 0.0, 0.0),
    4: (-28.744, -1.7788e-01, 6.9068e-01, 1.4463e-01, -1.4589e+00, 1.7466e+00, 0.0, 0.0),
    5: (59.497, 6.0773e-02, 1.0087e+00, -9.7445e-01, 6.6191e-01, 6.3247e-01, 0.0, 0.0),
    6: (-98.999, -6.0353e-01, 1.6035e+00, -7.0008e+00, 1.8586e+01, -2.4381e+01, 1.2677e+01, 0.0),
    7: (-98.997, -5.34e-01, 7.3794e-01, -1.6259e+00, 2.3264e+00, -1.3544e+00, 2.5963e-01, -2.1567e-04),
    8: (-1.604, -9.8591e-02, 5.238e-02, -1.2799e-01, 9.1951e-02, -2.7488e-02, 3.8219e-03, 0.0),
    9: (-30.334, -2.9705e-02, 9.5658e-02, -1.1032e-01, 6.2581e-02, -1.8643e-02, 2.7781e-03, -1.6281e-04),
    10: (-0.67384, -4.7129e-01, 4.5535e-01, -1.9593e-01, 5.0618e-02, -8.5697e-03, 9.2119e-04, -4.8198e-05),
    11: (-20.802, -2.0813e-01, 1.4668e-01, -6.2385e-02, 1.5997e-02, -2.5513e-03, 2.4242e-04, -1.0583e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
