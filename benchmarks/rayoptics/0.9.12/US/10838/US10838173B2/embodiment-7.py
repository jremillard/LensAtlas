"""US10838173B2/embodiment-7: miniature camera lens, 7 elements, 4.22 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.22 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.311, None),  # 1: stop
    (2.306, 0.5, (1.545, 56)),
    (17.75, 0.04, None),
    (2.101, 0.24, (1.66, 20.4)),
    (1.523, 0.416, None),  # 5
    (0.0, 0.091, None),
    (7.527, 0.276, (1.544, 56)),
    (4.416, 0.126, None),
    (4.976, 0.808, (1.544, 56)),
    (-5.007, 0.219, None),  # 10
    (-1.295, 0.31, (1.66, 20.4)),
    (-1.8, 0.04, None),
    (1.407, 0.364, (1.544, 56)),
    (1.842, 0.653, None),
    (1.76, 0.379, (1.534, 55.9)),  # 15
    (1.211, 0.55, None),
    (0.0, 0.285, (1.517, 64.2)),
    (0.0, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.51143, -2.161e-04, -5.7045e-03, 1.2959e-02, -2.3344e-02, 1.7543e-02, -5.8781e-03, 0.0),
    3: (28.976, -2.4388e-02, 9.3623e-02, -1.3943e-01, 9.7252e-02, -3.4372e-02, 3.7632e-03, 0.0),
    4: (-12.198, 4.3838e-02, -7.725e-03, -2.7683e-02, 1.323e-02, 2.1481e-03, -1.6543e-03, 0.0),
    5: (-3.001, -9.7708e-03, 4.022e-02, -1.798e-02, -2.2625e-02, 2.5187e-02, -6.522e-03, 0.0),
    7: (28.315, -1.0908e-01, 1.1048e-01, -2.251e-01, 2.3214e-01, -1.2873e-01, 2.9323e-02, 0.0),
    8: (-90.0, -7.6995e-02, 2.8844e-02, -1.0988e-01, 9.0697e-02, -2.0458e-02, 1.6207e-04, 0.0),
    9: (-14.825, -1.1999e-01, 1.601e-01, -2.4751e-01, 1.7812e-01, -5.5434e-02, 6.338e-03, 0.0),
    10: (0.58083, -1.7282e-01, 1.8002e-01, -1.0474e-01, 2.6362e-02, -1.8815e-03, 0.0, 0.0),
    11: (-2.5201, -1.5451e-01, 2.5996e-01, -1.9616e-01, 8.6807e-02, -1.9772e-02, 1.7589e-03, 0.0),
    12: (-0.66509, -8.3921e-02, 1.732e-01, -1.3478e-01, 6.1936e-02, -1.4268e-02, 1.3598e-03, -2.4102e-05),
    13: (-4.034, 1.7937e-02, -3.2483e-02, -1.2321e-03, 5.1019e-03, -2.0241e-03, 3.6988e-04, -2.5328e-05),
    14: (-0.74077, 7.5058e-04, -5.7045e-02, 2.5194e-02, -6.3076e-03, 9.7688e-04, -8.5855e-05, 3.1845e-06),
    15: (-10.545, -1.7533e-01, 4.9811e-02, -3.6951e-03, -6.2791e-04, 1.4873e-04, -1.1285e-05, 3.0399e-07),
    16: (-5.3023, -1.2251e-01, 4.4837e-02, -1.1612e-02, 1.9701e-03, -1.9568e-04, 1.0396e-05, -2.3201e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
