"""US11016272B2/example-9: miniature camera lens, 9 elements, 5.62 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.62 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.41, 0.765, (1.5443, 55.9)),  # 1
    (9.557, 0.05, None),  # 2: stop
    (3.831, 0.24, (1.6707, 19.2)),
    (2.752, 0.379, None),
    (12.093, 0.352, (1.5443, 55.9)),  # 5
    (-407.953, 0.161, None),
    (-32.648, 0.4, (1.5443, 55.9)),
    (-8.404, 0.129, None),
    (-7.273, 0.298, (1.5443, 55.9)),
    (-11.011, 0.168, None),  # 10
    (-3.433, 0.412, (1.6707, 19.2)),
    (-4.777, 0.08, None),
    (-34.551, 0.641, (1.5443, 55.9)),
    (-4.183, 0.026, None),
    (5.706, 0.645, (1.5443, 55.9)),  # 15
    (6.84, 0.61, None),
    (826.452, 0.601, (1.5443, 55.9)),
    (2.705, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.691, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2138, 2.437e-03, -4.046e-04, 1.772e-03, -8.446e-04, 2.477e-04, 1.026e-05, -8.781e-06),
    2: (0.0, -2.041e-02, 2.862e-02, -1.827e-02, 7.056e-03, -1.221e-03, -9.036e-05, 4.995e-05),
    3: (-3.695, -4.437e-02, 3.194e-02, -1.688e-02, 6.304e-03, -7.906e-04, -2.695e-04, 1.157e-04),
    4: (-8.276, 1.695e-02, -1.258e-02, 1.324e-02, -1.01e-02, 9.186e-03, -5.022e-03, 1.338e-03),
    5: (0.0, -1.506e-02, -9.879e-03, 5.22e-04, -3.606e-03, 2.341e-03, 1.534e-03, -1.002e-03),
    6: (0.0, -2.466e-02, -2.492e-02, 1.184e-02, -2.937e-03, 1.566e-03, 1.699e-03, -9.831e-04),
    7: (0.0, -2.631e-02, -2.97e-02, -9.661e-05, 1.067e-02, 1.336e-03, -3.554e-03, 9.17e-04),
    8: (0.0, 8.258e-03, -5.444e-02, 4.873e-03, 3.731e-03, 2.331e-03, -2.213e-03, 5.137e-04),
    9: (0.0, 7.014e-03, -5.507e-02, 8.574e-03, -1.823e-03, 1.028e-03, 1.813e-03, -6.291e-04),
    10: (0.0, -2.811e-02, -1.703e-02, 1.63e-03, 1.654e-03, 1.435e-04, -7.561e-05, -4.622e-06),
    11: (2.498, -1.107e-02, 2.425e-02, -9.932e-03, 4.061e-03, -1.122e-03, 1.659e-04, -8.125e-06),
    12: (-5.224, -4.191e-02, 3.128e-02, -1.154e-02, 3.023e-03, -6.081e-04, 1.002e-04, -1.004e-05),
    13: (0.0, -8.188e-03, 1.083e-02, -6.359e-03, 1.041e-03, 1.043e-04, -8.669e-05, 1.113e-05),
    14: (0.0, 3.091e-02, -3.652e-03, 4.085e-04, -1.955e-04, 9.988e-06, 1.876e-06, 8.842e-09),
    15: (1.715, -8.358e-03, -5.354e-04, -2.437e-03, 7.278e-04, -9.71e-05, 7.374e-06, -2.555e-07),
    16: (0.0, 1.034e-02, -4.258e-03, -2.632e-04, 1.903e-04, -1.909e-05, 2.464e-07, 2.591e-08),
    17: (0.0, -5.151e-02, 1.476e-02, -2.109e-03, 2.187e-04, -1.61e-05, 5.152e-07, 2.342e-10),
    18: (-5.107, -4.63e-02, 1.316e-02, -2.725e-03, 3.514e-04, -2.629e-05, 1.043e-06, -1.708e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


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
