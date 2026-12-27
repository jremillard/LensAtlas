"""US9348113B2/table-12: miniature camera lens, 7 elements, 4.587 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.587 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.30194, None),  # 1: stop
    (1.67885, 0.502569, (1.565, 58)),
    (12.71698, 0.05, None),
    (5.38574, 0.23, (1.65, 21.4)),
    (2.44192, 0.21546, None),  # 5
    (-3.31318, 0.267964, (1.514, 56.8)),
    (-2.43029, 0.05, None),
    (4.17348, 0.23, (1.607, 26.6)),
    (3.34488, 0.18252, None),
    (7.24726, 0.204591, (1.65, 21.4)),  # 10
    (8.96491, 0.811146, None),
    (57.40191, 0.530414, (1.514, 56.8)),
    (-3.5003, 0.628252, None),
    (-2.47689, 0.447587, (1.514, 56.8)),
    (3.38613, 0.2, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.2799, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.19498, 8.68431e-03, 2.05199e-03, 5.46113e-03, -1.77602e-03, 0.0, 0.0),
    3: (25.965245, 2.06667e-02, -1.55116e-02, 1.50417e-02, -6.27543e-03, 0.0, 0.0),
    4: (-24.834588, -5.42623e-03, -4.5702e-03, -1.68343e-02, 1.30266e-02, 0.0, 0.0),
    5: (-4.835407, 1.02033e-02, 1.60935e-02, -2.02109e-02, 1.81509e-02, 0.0, 0.0),
    6: (-11.460294, 9.75389e-02, -5.86134e-03, 1.02915e-01, -4.3346e-02, 0.0, 0.0),
    7: (-14.363279, 3.11015e-02, 8.0427e-02, 1.02785e-02, 1.56694e-02, 0.0, 0.0),
    8: (-50.0, -6.55395e-02, -9.07258e-03, -6.6119e-03, 1.72045e-02, 0.0, 0.0),
    9: (-31.574844, -7.29455e-02, -5.96674e-03, -2.2949e-02, 2.11657e-02, 3.22496e-03, -1.37062e-03),
    10: (9.635245, 8.8611e-04, -1.23165e-02, -6.94666e-03, 7.53306e-04, 0.0, 0.0),
    11: (8.366551, -9.10165e-04, 5.36757e-03, -2.66396e-03, -1.43452e-03, 8.75091e-04, -1.5964e-04),
    12: (-50.0, 3.54135e-02, -2.75135e-02, 5.09075e-03, -9.81173e-04, 5.64122e-05, -2.87791e-05),
    13: (-22.578376, 3.89278e-02, -1.3372e-02, 3.37191e-04, 8.08761e-05, 5.48106e-06, -2.51294e-06),
    14: (-0.421387, -2.57528e-02, 4.52341e-03, 2.25092e-04, 8.52708e-06, -5.52365e-06, 1.10684e-07),
    15: (-50.0, -3.30133e-02, 4.61348e-03, -8.64463e-04, 3.11316e-05, 4.27694e-06, -6.34271e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
