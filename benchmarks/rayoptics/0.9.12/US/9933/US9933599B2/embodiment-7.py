"""US9933599B2/embodiment-7: miniature camera lens, 5 elements, 2.966 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.966 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.097898, None),  # 1: stop
    (2.13535, 0.391231, (1.565, 58)),
    (5.09606, 0.334537, None),
    (2.9345, 0.2, (1.65, 21.4)),
    (2.33906, 0.145155, None),  # 5
    (2.36896, 0.2, (1.65, 21.4)),
    (3.52619, 0.202555, None),
    (-1.97907, 0.894149, (1.565, 58)),
    (-0.83421, 0.05, None),
    (1.55877, 0.390135, (1.65, 21.4)),  # 10
    (0.74994, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.942238, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.99186, -1.64815e-02, 9.21523e-03, -7.06433e-02, -5.55626e-02, 2.12035e-01, -1.90279e-01),
    3: (-21.944368, -5.08134e-02, -5.7342e-02, -3.77935e-02, 1.94906e-02, -3.49577e-02, -1.26774e-03),
    4: (-29.143172, -2.11536e-02, -1.33236e-01, -7.41011e-02, -5.94791e-03, -5.78994e-02, 4.79431e-02),
    5: (-22.432959, -1.41374e-02, -3.59735e-02, -1.31099e-01, 7.55584e-02, -1.56888e-02, -4.46947e-03),
    6: (-21.274909, -7.28374e-02, -1.49932e-01, -3.64658e-02, 1.81016e-01, -8.70499e-02, 1.09262e-02),
    7: (-4.914206, -7.74476e-02, -9.56477e-02, 1.73302e-02, 3.99495e-02, 4.3705e-03, -8.13168e-03),
    8: (-12.001245, -4.36886e-03, 5.92608e-02, -1.94628e-02, -1.27319e-02, 1.56128e-02, -4.0137e-03),
    9: (-3.752271, -1.31567e-01, 2.6888e-02, 9.45808e-03, -4.61711e-04, 9.98878e-04, 2.87577e-04),
    10: (-0.463748, -2.34868e-01, 3.4136e-02, 4.83975e-03, -4.48629e-03, -2.63671e-04, 2.76473e-04),
    11: (-4.148617, -9.42027e-02, 2.18852e-02, -3.40418e-03, -5.1001e-05, 6.4995e-05, -3.9529e-06),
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
