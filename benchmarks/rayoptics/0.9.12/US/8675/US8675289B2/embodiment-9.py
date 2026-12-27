"""US8675289B2/embodiment-9: miniature camera lens, 5 elements, 2.94 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.94 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.163, None),  # 1: stop
    (1.36588, 0.455, (1.544, 55.9)),
    (5.515, 0.175, None),
    (4.1947, 0.24, (1.64, 23.3)),
    (1.69038, 0.126, None),  # 5
    (4.7708, 0.354, (1.544, 55.9)),
    (-2.24861, 0.395, None),
    (-0.63162, 0.26, (1.64, 23.3)),
    (-0.7422, 0.03, None),
    (2.24473, 0.852, (1.544, 55.9)),  # 10
    (1.17801, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.205248, -1.74279e-03, -4.43386e-02, -8.55116e-02, 5.15869e-01, -1.10184e+00, 8.55185e-02, 0.0),
    3: (-28.1262, -1.86875e-01, 1.49446e-01, -5.16928e-01, 1.1255e-01, 2.45858e-02, -1.22676e-01, 0.0),
    4: (-90.0, -4.94358e-01, 7.663e-01, -1.68079e+00, 1.39654e+00, -4.66057e-02, 7.84949e-02, 0.0),
    5: (-18.8296, -2.33795e-01, 4.08113e-01, -5.4669e-01, 1.12255e-01, -3.7384e-02, 1.52831e-02, 0.0),
    6: (-90.0, -2.1828e-01, 2.81806e-02, 6.3622e-01, -4.07933e-01, -1.70491e+00, 2.94968e+00, -1.818e+00),
    7: (2.2617, -1.15231e-01, -2.34306e-03, 1.08988e-01, 6.25615e-01, -5.25303e-01, -2.83428e-05, 0.0),
    8: (-2.35496, 1.24075e-01, -7.77027e-01, 1.34947e+00, -1.1109e+00, 1.89653e-01, 4.02431e-01, -4.23905e-01),
    9: (-0.755339, 4.58994e-01, -3.68514e-01, 1.34232e-01, 2.14392e-01, -1.27683e-01, -1.59697e-01, 1.33108e-01),
    10: (-20.6502, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-8.01449, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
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
