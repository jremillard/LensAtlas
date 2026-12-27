"""US8605368B2/embodiment-5: miniature camera lens, 5 elements, 2.78 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.78 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.09003, 0.402, (1.592, 68.4)),
    (6.0986, 0.148, None),
    (-3.0697, 0.229, (1.65, 21.4)),
    (-6.9814, 0.196, None),  # 5
    (-26.1828, 0.22, (1.65, 21.4)),
    (11.0791, 0.157, None),
    (-2.76389, 0.575, (1.544, 55.9)),
    (-0.77158, 0.297, None),
    (-1.95953, 0.319, (1.544, 55.9)),  # 10
    (1.42009, 0.4, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.67973, 4.49696e-01, -5.98649e-01, 1.18539e+00, -2.16258e+00, -5.10714e-01, -3.31404e-01),
    3: (-2.97689, -9.12473e-02, -2.42864e-01, -1.07963e+00, 1.21213e+00, -3.04177e+00, 2.22908e+00),
    4: (-11.588, 4.568e-02, -1.80708e-01, 3.3485e-03, -2.51159e+00, 7.92586e+00, -4.23425e+00),
    5: (-1.0, 2.01468e-01, 1.02786e-01, 2.66699e-01, -8.79799e-01, 2.85742e+00, 5.61982e-01),
    6: (-20.0, -4.44756e-01, -2.67851e-01, 1.2626e+00, -1.79579e+00, 2.39354e-01, -1.78565e-02),
    7: (-20.0, -3.23311e-01, -1.19609e-01, 5.0658e-01, -2.61507e-01, 4.31933e-01, -1.30919e-01),
    8: (2.72635, 3.50063e-02, 1.65837e-01, -8.04301e-01, 1.52063e+00, -1.09242e+00, 2.40971e-01),
    9: (-3.57182, -2.14783e-01, 4.67673e-01, -4.3627e-01, 3.09587e-01, -1.23383e-01, 1.2371e-02),
    10: (-12.2383, -1.0475e-01, -2.85636e-02, 4.62428e-02, -4.35087e-03, -2.08971e-03, -4.60231e-05),
    11: (-15.1834, -1.17235e-01, 4.20254e-02, -2.05621e-02, 6.85791e-03, -1.51928e-03, 1.40055e-04),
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
