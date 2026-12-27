"""US9057868B1/embodiment-10: miniature camera lens, 5 elements, 3 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (2.16, 0.44, (1.544, 56.5)),
    (-64.63, 0.2, None),
    (5.35, 0.23, (1.642, 22)),
    (2.38, 0.11, None),  # 5
    (-30.0, 0.62, (1.515, 57)),
    (-2.13, 0.3, None),
    (-0.69, 0.28, (1.515, 57)),
    (-0.68, 0.07, None),
    (1.39, 0.61, (1.544, 56.5)),  # 10
    (0.85, 0.45, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-27.785, 2.8844e-01, -7.318e-01, 1.0208e+00, -8.1059e-01, -2.9375e-01, 3.7591e-01, 0.0),
    3: (12.955, -1.658e-01, 2.7465e-02, -3.4656e-01, 3.3711e-01, 1.4618e-01, -5.938e-01, 1.652e-01),
    4: (28.444, -3.4633e-01, 9.1484e-03, 1.2758e-01, -8.1426e-01, 1.7274e+00, -1.1832e+00, -7.6163e-02),
    5: (-14.996, -9.0571e-02, 4.4201e-02, -9.1591e-02, 7.5314e-02, -2.0793e-01, 3.2465e-01, -1.6182e-01),
    6: (-40.0, -5.1405e-02, 1.7686e-01, -4.4608e-02, -4.2946e-01, 2.1613e-01, 3.4451e-01, -2.1933e-01),
    7: (-1.8732, -1.4115e-01, 1.8189e-01, -2.6436e-01, 6.9739e-01, -6.5332e-01, -1.2702e-01, 2.296e-01),
    8: (-3.2459, -3.407e-01, 1.8055e-01, 3.206e-01, 4.0533e-02, -2.459e-01, -2.748e-01, 2.3512e-01),
    9: (-2.2407, -2.0436e-01, 4.4439e-02, 1.5224e-01, 2.5166e-02, -7.5839e-02, 1.2702e-03, 1.196e-02),
    10: (-0.67155, -4.1407e-01, 2.8612e-01, -1.9439e-01, 8.2476e-02, -1.6775e-02, 1.7984e-04, 3.1837e-04),
    11: (-4.6164, -8.4559e-02, 3.2908e-02, -1.2265e-02, 2.9146e-03, -4.0555e-04, 2.2389e-05, 0.0),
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
