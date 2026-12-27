"""US8488259B2/embodiment-1: miniature camera lens, 5 elements, 4.32 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.32 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.55123, 0.69, (1.544, 55.9)),  # 1
    (-19.4213, -0.019, None),
    (0.0, 0.087, None),  # 3: stop
    (-18.4418, 0.38, (1.632, 23.4)),
    (4.3568, 0.139, None),  # 5
    (0.0, 0.387, None),
    (-3.5878, 0.336, (1.632, 23.4)),
    (-5.945, -0.172, None),
    (0.0, 0.393, None),
    (-3.2465, 0.883, (1.544, 55.9)),  # 10
    (-0.72992, -0.622, None),
    (0.0, 0.802, None),
    (-1.74751, 0.4, (1.53, 55.8)),
    (1.48582, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.08864, 2.46838e-01, -2.31593e-01, 2.01178e-01, -1.31128e-01, 4.10997e-02, -1.66392e-02),
    2: (1.0, -1.1521e-02, 5.4379e-02, -2.62985e-01, 3.97103e-01, -3.24745e-01, 1.07361e-01),
    4: (-20.0, 2.97528e-02, -1.07082e-02, 2.77809e-01, -9.81314e-01, 1.42254e+00, -7.1628e-01),
    5: (-1.75275, 4.29207e-02, 1.359e-02, 1.28708e-01, -3.00708e-01, 4.47389e-01, -1.67673e-01),
    7: (-45.8299, -2.672e-01, -1.47276e-01, 3.66474e-01, -4.08076e-01, 2.87589e-01, 0.0),
    8: (-46.7507, -1.10874e-01, -1.48853e-01, 1.81931e-01, -4.3383e-02, 6.9553e-03, 0.0),
    10: (4.67284, -2.0458e-02, 8.12903e-02, -2.22497e-01, 2.99115e-01, -1.68396e-01, 3.55437e-02),
    11: (-3.27795, -1.37386e-01, 1.43288e-01, -1.24426e-01, 6.65884e-02, -1.66803e-02, 1.41623e-03),
    13: (-15.2633, -1.65381e-02, -2.65918e-02, 1.20919e-02, -8.58655e-04, -1.94919e-04, 2.19382e-05),
    14: (-16.0677, -5.73737e-02, 1.66625e-02, -6.04967e-03, 1.5e-03, -2.17102e-04, 1.36769e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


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
