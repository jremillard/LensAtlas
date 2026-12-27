"""US12775150B2/embodiment-9: wide-angle lens, 6 elements, 2.38 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.38 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.9406, 0.61, (1.544, 56)),  # 1
    (2.9046, 1.477, None),
    (-2.7097, 0.69, (1.544, 55.5)),
    (-1.3481, 0.033, None),
    (1.639, 0.382, (1.614, 25.6)),  # 5
    (1.0863, 0.224, None),
    (0.0, -0.105, None),  # 7: stop
    (1.9326, 0.83, (1.544, 56)),
    (-2.7441, 0.033, None),
    (12.705, 0.311, (1.68, 18.2)),  # 10
    (4.6894, 0.28, None),
    (0.0, 0.488, None),
    (11.6048, 0.723, (1.535, 55.9)),
    (2.5495, 0.444, None),
    (0.0, 0.333, (1.517, 64.2)),  # 15
    (0.0, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (90.0, -3.39151e-03, 2.47264e-03, -4.46744e-04, 4.27332e-05, -2.1478e-06, 4.62677e-08, 0.0, 0.0, 0.0),
    2: (0.243432, 7.87842e-04, 2.33872e-04, 5.09107e-03, -2.69378e-03, 8.01244e-04, -9.89861e-05, 0.0, 0.0, 0.0),
    3: (-1.99846, -5.40879e-02, 6.10059e-02, -3.83529e-02, 1.26329e-02, -1.68069e-03, 3.35765e-05, 0.0, 0.0, 0.0),
    4: (-7.0388, -1.32113e-02, -5.2567e-03, 1.50799e-02, -1.27093e-02, 5.14701e-03, -6.59606e-04, 0.0, 0.0, 0.0),
    5: (-5.37137, 9.1192e-02, 2.02667e-01, -8.89066e-01, 1.35976e+00, -1.27464e+00, 4.87964e-01, 0.0, 0.0, 0.0),
    6: (-0.731402, -5.67007e-01, 1.20124e+00, 5.34017e-01, -1.84094e+01, 7.11516e+01, -1.38662e+02, 1.38752e+02, -5.57182e+01, 0.0),
    8: (1.14311, -7.40507e-02, 2.29821e-01, 9.64263e-02, -1.39193e+00, 2.2223e+00, -1.18135e+00, 0.0, 0.0, 0.0),
    9: (2.37223, -8.27546e-01, 4.16028e+00, -1.22087e+01, 2.05075e+01, -1.82181e+01, 6.75629e+00, 0.0, 0.0, 0.0),
    10: (-72.605, -9.17774e-01, 3.67136e+00, -1.07131e+01, 1.79206e+01, -1.69249e+01, 7.71718e+00, -1.08555e+00, 0.0, 0.0),
    11: (-63.6448, -1.08921e-01, 2.83722e-01, -3.3118e-01, -1.00318e-01, 7.22916e-01, -6.81678e-01, 2.07416e-01, 0.0, 0.0),
    13: (-46.227, -1.92794e-01, 2.04805e-01, -3.04207e-01, 3.64622e-01, -2.87612e-01, 1.419e-01, -4.15831e-02, 6.57355e-03, -4.29679e-04),
    14: (-0.0495736, -1.77505e-01, 1.18794e-01, -8.88662e-02, 5.08146e-02, -2.03616e-02, 5.42099e-03, -9.1002e-04, 8.66475e-05, -3.53258e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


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
