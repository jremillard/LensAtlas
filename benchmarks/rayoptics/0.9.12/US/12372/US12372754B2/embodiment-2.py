"""US12372754B2/embodiment-2: miniature camera lens, 6 elements, 0.56 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.56 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.27, 0.599, (1.804, 46.5)),  # 1
    (0.97, 0.999, None),
    (-1.545, 0.454, (1.544, 56)),
    (2.423, 0.041, None),
    (1.998, 0.542, (1.671, 19.2)),  # 5
    (-4.479, 0.19, None),
    (0.0, -0.015, None),  # 7: stop
    (0.819, 0.527, (1.544, 56)),
    (-0.627, 0.086, None),
    (-0.366, 0.268, (1.661, 20.4)),  # 10
    (-1.075, 0.033, None),
    (0.777, 0.53, (1.544, 56)),
    (3.102, 0.312, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.23, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (1.2322, 1.1481e-01, 5.4202e-03, -1.5024e-02, -6.6354e-02, -4.8056e-02, 8.0132e-02, 4.0038e-02, -1.5732e-02, -2.033e-01),
    4: (-12.722, -9.4634e-02, -3.3652e-01, -3.0905e-01, -1.1537e-01, 4.7984e-02, -1.7356e-01, 5.7837e-03, 5.1439e-01, 2.1682e+00),
    5: (-13.574, 8.9272e-02, 3.1318e-02, 1.3303e-01, 1.3303e-01, 1.8828e+00, 6.8885e-01, -5.1247e+00, -2.301e+01, -2.5387e+01),
    6: (-27.889, 4.0746e-03, 9.5158e-01, 1.5611e+00, 3.1432e+00, 1.94e+01, 2.1183e+01, 2.7452e+02, -5.854e+02, -9.5116e+03),
    8: (-21.544, 3.5335e+00, -4.1564e+01, 3.0756e+02, -1.5121e+03, 2.6341e+03, -1.3472e+04, 2.8929e+04, 9.4623e+04, -4.7799e+05),
    9: (-5.8995, -3.9565e+00, 1.7924e+01, -9.0458e+01, 1.6996e+02, -1.2562e+02, -8.9673e+02, 4.0733e+03, -2.2232e+03, -2.5062e+04),
    10: (-4.5864, -4.6847e+00, 5.66e+01, -3.5455e+02, 8.6926e+02, -1.3132e+02, -5.2727e+01, -2.3321e+02, 1.3218e+03, -2.1977e+04),
    11: (-11.748, 9.2595e-01, 6.296e+00, -2.5897e+01, 2.2068e+01, 3.0455e-01, 1.9311e+02, -3.0328e+02, 6.999e+02, 1.4018e+03),
    12: (-4.2151, -2.9411e-01, 3.494e+00, -1.1435e+01, 1.8724e+01, -6.2288e+00, -3.3521e+01, 4.3624e+01, 5.6273e+00, -1.9764e+01),
    13: (-99.816, 2.337e-02, -2.3981e-01, 3.1071e+00, -2.0408e+00, -8.3064e+00, 6.4365e+00, 2.3532e+00, -2.5679e+00, 9.9174e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
