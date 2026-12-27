"""US9268116B2/embodiment-10: miniature camera lens, 6 elements, 3.74 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.74 / 2.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.463, 0.565, (1.544, 55.9)),
    (-27.626, 0.05, None),
    (-4.112, 0.23, (1.632, 23.4)),
    (-30.905, 0.411, None),  # 5
    (-7.028, 0.21, (1.64, 23.3)),
    (-21.93, 0.05, None),
    (-11.801, 0.409, (1.535, 56.3)),
    (9.059, 0.09, None),
    (15.581, 0.803, (1.544, 55.9)),  # 10
    (-1.117, 0.185, None),
    (-4.892, 0.62, (1.544, 55.9)),
    (1.253, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.4077, 1.3815e-01, -8.9194e-02, 2.5408e-01, -6.7475e-01, 8.4996e-01, -4.9201e-01),
    3: (-10.459, -7.9686e-02, 1.0719e-01, -7.1259e-02, -3.8997e-01, 7.3662e-01, -4.0012e-01),
    4: (-28.384, -4.2738e-02, 1.2186e-01, 2.8217e-01, -1.2773e+00, 1.7794e+00, -7.4908e-01),
    5: (3.0, 2.7396e-02, 8.6705e-02, -1.149e-01, 7.9771e-02, -1.219e-01, 1.633e-01),
    6: (-30.0, -3.7734e-01, 3.105e-02, -2.5798e-01, 5.9581e-01, -2.9837e-01, 0.0),
    7: (-30.0, -2.2568e-01, -9.4975e-03, 9.0841e-02, 9.6897e-02, -2.0428e-02, -1.9584e-02),
    8: (3.0, -1.2954e-02, 4.6049e-03, 1.4314e-02, -1.9955e-03, 6.0048e-03, -2.7848e-03),
    9: (-30.0, -6.1297e-02, -4.2322e-02, -9.868e-03, 5.4813e-03, 5.1323e-03, 7.1285e-04),
    10: (-30.0, 4.2726e-02, -1.254e-03, -1.3291e-01, 1.3244e-01, -6.3553e-02, 1.2124e-02),
    11: (-5.076, -3.6925e-02, 1.6222e-01, -1.1038e-01, 3.2626e-02, -4.5165e-03, 2.3012e-04),
    12: (-9.2765, -4.4735e-02, -2.6653e-02, 2.5519e-02, -7.3833e-03, 9.5619e-04, -4.1725e-05),
    13: (-7.4572, -6.4802e-02, 2.326e-02, -6.9756e-03, 1.315e-03, -1.6361e-04, 9.5475e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
