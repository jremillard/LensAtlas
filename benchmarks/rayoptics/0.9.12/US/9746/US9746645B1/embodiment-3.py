"""US9746645B1/embodiment-3: miniature camera lens, 6 elements, 6.243 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.243 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01, None),  # 1: stop
    (7.271057662, 1.035, (1.545, 55.96)),
    (33.32928602, 0.0, None),
    (0.0, 0.616, None),
    (14.08987335, 0.375, (1.642, 22.46)),  # 5
    (7.18049011, 0.157, None),
    (18.47477706, 0.78, (1.545, 55.96)),
    (11.27777829, 0.178, None),
    (4.951165365, 0.927, (1.545, 55.96)),
    (19.87269999, 0.794, None),  # 10
    (-5.46880598, 1.6, (1.545, 55.96)),
    (-1.700151029, 0.1, None),
    (3.414823576, 1.007, (1.642, 22.46)),
    (1.446290142, 1.549, None),
    (0.0, 0.5, (1.517, 64.13)),  # 15
    (0.0, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-14.60957, 9.644842e-03, -1.058531e-02, 7.827041e-03, -3.516323e-03, 8.87781e-04, -1.167598e-04, 5.999381e-06, 1.181645e-09),
    3: (0.0, -6.110283e-03, -4.933595e-04, 1.388126e-04, -2.220587e-04, 8.657235e-05, -1.673947e-05, 1.144677e-06, 0.0),
    5: (0.0, -1.550167e-02, -1.368995e-04, -2.051631e-03, 1.637192e-03, -5.904673e-04, 1.013616e-04, -7.179409e-06, 0.0),
    6: (-15.65098, -1.769357e-03, -2.820005e-03, 4.824916e-04, 9.935436e-05, -5.114667e-05, 6.810588e-06, -3.204984e-07, 0.0),
    7: (0.0, 1.254246e-03, 5.04154e-04, -1.038601e-03, 3.702266e-04, -7.333307e-05, 7.035409e-06, -2.446854e-07, 0.0),
    8: (0.0, -1.80976e-02, 1.059257e-03, 5.04539e-04, -2.486326e-04, 3.879171e-05, -2.866746e-06, 9.608257e-08, 0.0),
    9: (-0.3409466, -1.661466e-02, -1.228381e-03, 1.032988e-03, -2.89421e-04, 3.643262e-05, -2.012345e-06, 3.907432e-08, 0.0),
    10: (0.0, -5.475098e-03, -1.47303e-03, 3.253684e-04, -5.268586e-05, 2.927109e-06, 1.218964e-07, -1.046565e-08, 0.0),
    11: (0.8280738, -8.025133e-03, -6.3419e-04, 4.964465e-04, -1.749933e-04, 3.122181e-05, -2.389e-06, 6.5169e-08, 0.0),
    12: (-1.338062, 2.002636e-02, -8.252725e-03, 1.944194e-03, -3.377086e-04, 3.718866e-05, -2.099656e-06, 4.600067e-08, 0.0),
    13: (-19.91639, 8.708716e-03, -2.091124e-03, 2.499413e-04, -2.07037e-05, 1.050923e-06, -2.875814e-08, 3.224861e-10, 0.0),
    14: (-4.46355, 1.172766e-06, -1.920364e-04, 9.486614e-06, -1.975383e-07, 1.004622e-09, 1.261128e-11, -7.22627e-14, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
