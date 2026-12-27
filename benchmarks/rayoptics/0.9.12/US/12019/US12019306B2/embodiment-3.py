"""US12019306B2/embodiment-3: wide-angle lens, 6 elements, 1.66 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.66 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.0765, 0.648, (1.545, 56.1)),  # 1
    (5.9906, 1.178, None),
    (0.0, -0.362, None),
    (1.6924, 0.455, (1.639, 23.5)),
    (2.7641, 0.341, None),  # 5
    (0.0, -0.06, None),  # 6: stop
    (2.5267, 0.933, (1.544, 56)),
    (-2.1182, -0.164, None),
    (0.0, 0.257, None),
    (-5.1574, 0.34, (1.686, 18.4)),  # 10
    (14.1004, 0.221, None),
    (8.5675, 0.836, (1.544, 56)),
    (-0.8523, 0.03, None),
    (2.6156, 0.395, (1.614, 25.6)),
    (0.7022, 0.68, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-15.9715, 1.05434229e-01, -6.29546716e-02, 2.84095823e-02, -9.32238551e-03, 2.15421345e-03, -3.38287752e-04, 3.4204106e-05, -2.00404883e-06, 5.16083285e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-19.1465, 3.32047137e-01, -1.91927185e-01, 3.16742081e-02, 1.28382919e-01, -1.81428552e-01, 1.15811245e-01, -3.68348469e-02, 4.63881651e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.978948, 1.987188e-02, -5.96157566e-02, 1.04640805e-01, -1.73056168e-01, 2.22908466e-01, -1.30410676e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 1.54723741e-01, -2.42812839e-01, 2.60979374e+00, -1.29558128e+01, 4.12739975e+01, -7.71804728e+01, 7.79018713e+01, -3.35891992e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.51041, 4.51105985e-02, 1.49291534e-01, -8.06498397e-01, 1.50838173e+00, -9.55268899e-01, -2.38445778e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (3.02947, -2.96244777e-01, -4.71028385e-02, 1.21637336e+00, -4.64314182e+00, 6.92774542e+00, -3.89432701e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (1.68772, -5.10117897e-01, 6.18948478e-01, -2.42173822e+00, 8.14762594e+00, -1.8707644e+01, 2.17266256e+01, -1.00004316e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-89.8245, -1.96192296e-01, 1.8640967e-01, -1.73669571e-01, 3.15925262e-01, -4.54907605e-01, 3.28135506e-01, -8.74396921e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-82.7009, 9.16451936e-02, -1.50201251e-01, 8.31575423e-02, 3.51894111e-02, -6.64261977e-02, 3.35495931e-02, -7.80993309e-03, 7.17566309e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-6.87621, -1.98492649e-02, 1.19359862e-01, -5.75343592e-02, -3.35066434e-01, 6.61045173e-01, -5.66197308e-01, 2.76439269e-01, -8.2358606e-02, 1.48718682e-02, -1.50010361e-03, 6.49868616e-05, 0.0, 0.0, 0.0),
    14: (0.162998, -1.32640154e-01, -2.2157484e-01, 8.1399901e-01, -1.51943785e+00, 1.710014e+00, -1.2466978e+00, 6.1928415e-01, -2.15692429e-01, 5.31752067e-02, -9.1867299e-03, 1.07414414e-03, -7.8839843e-05, 3.08616656e-06, -4.07149584e-08),
    15: (-5.68894, -9.38848506e-02, 4.55500893e-02, 3.36115678e-02, -1.35607428e-01, 1.71011658e-01, -1.26637173e-01, 6.26498598e-02, -2.17481127e-02, 5.38813818e-03, -9.4957121e-04, 1.16343827e-04, -9.41919331e-06, 4.52819138e-07, -9.7815406e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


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
