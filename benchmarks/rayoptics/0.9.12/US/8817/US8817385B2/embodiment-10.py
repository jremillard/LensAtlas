"""US8817385B2/embodiment-10: miniature camera lens, 5 elements, 2.89 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.89 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.044, None),  # 1: stop
    (1.488, 0.667, (1.544, 55.9)),
    (-8.097, 0.171, None),
    (-2.691, 0.25, (1.64, 23.3)),
    (-45.454, 0.183, None),  # 5
    (-3.27, 0.417, (1.544, 55.9)),
    (-0.716, 0.15, None),
    (-0.577, 0.26, (1.65, 21.4)),
    (-0.719, 0.323, None),
    (-6.07, 0.329, (1.535, 56.3)),  # 10
    (1.244, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13314, -3.145e-02, 4.4657e-02, -6.1509e-01, 1.318e+00, -1.1483e+00, -1.6342e+00, 0.0),
    3: (-1.0, -2.7115e-01, -7.0868e-02, -5.221e-01, -1.4708e-01, 1.3608e+00, -1.2107e+00, 0.0),
    4: (-1.0, -5.2289e-01, 3.8551e-01, -1.3528e+00, 1.508e+00, 4.0921e-01, -4.5937e-01, 0.0),
    5: (-1.0, -3.0427e-01, 3.8703e-01, -6.5783e-01, 1.2567e-01, 1.0951e+00, -9.0948e-01, 0.0),
    6: (-1.0, -2.0767e-01, 1.9976e-01, 1.8066e-01, -2.8129e-01, -1.1903e+00, 3.433e+00, -2.362e+00),
    7: (-0.50197, 6.9219e-01, -2.0408e-01, 1.229e-01, 3.503e-01, -3.1276e-01, 2.2792e-01, 2.9514e-02),
    8: (-2.1865, 7.6563e-01, -8.8251e-01, 7.3659e-01, -6.4094e-01, 2.5913e-01, 1.9423e-01, -2.4404e-01),
    9: (-2.3794, 3.7611e-01, -3.1599e-01, 1.7677e-01, 4.6446e-02, -8.2029e-02, -4.3235e-02, 3.6084e-02),
    10: (-0.89434, -1.6609e-01, 1.0374e-01, -8.4208e-02, 4.7148e-02, 2.3663e-02, -3.1075e-02, 7.4468e-03),
    11: (-9.8599, -1.2727e-01, 7.7821e-02, -4.5949e-02, 1.4083e-02, -1.0027e-03, -5.0648e-04, 8.3624e-05),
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
