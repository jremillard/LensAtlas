"""US8253843B2/embodiment-1: miniature camera lens, 4 elements, 3.3 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.3 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.3473, 0.502, (1.544, 56.1)),  # 1
    (6.3467, 0.047, None),
    (0.0, 0.59, None),  # 3: stop
    (-1.47293, 0.316, (1.632, 23.4)),
    (-2.13658, 0.295, None),  # 5
    (1.68423, 0.366, (1.53, 55.8)),
    (1.65909, 0.324, None),
    (1.14839, 0.41, (1.53, 55.8)),
    (0.99042, 0.2, None),
    (0.0, 0.3, (1.517, 64.1)),  # 10
    (0.0, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.659, 1.74776e-01, -1.50051e-01, 2.03865e-01, -2.50631e-01, 0.0, 0.0),
    2: (-65.9319, -1.47749e-02, -6.79355e-02, -8.7198e-02, 0.0, 0.0, 0.0),
    4: (2.43333, -1.47806e-01, 5.32921e-01, -5.34106e-01, 1.18175e+00, 0.0, 0.0),
    5: (4.1924, -2.36922e-01, 4.96371e-01, -2.66505e-01, 3.89742e-01, 0.0, 0.0),
    6: (-5.09682, -1.62471e-01, 7.58587e-02, -4.22122e-02, 6.9553e-03, 0.0, 0.0),
    7: (-13.1678, -5.15453e-03, -4.87077e-02, 2.35423e-02, -9.75276e-03, 2.24217e-03, -3.07996e-04),
    8: (-2.21724, -5.95111e-01, 5.76464e-01, -3.56771e-01, 1.20371e-01, -1.98144e-02, 1.25127e-03),
    9: (-3.88017, -3.14734e-01, 2.39193e-01, -1.20334e-01, 3.05639e-02, -3.74267e-03, 1.9639e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
