"""US10162154B2/embodiment-4: miniature camera lens, 5 elements, 3.634 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.634 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01, None),  # 1: stop
    (2.4646678, 0.538, (1.515, 56.55)),
    (12.86915025, 0.0, None),
    (0.0, 0.261, None),
    (6.755126656, 0.209, (1.642, 22.46)),  # 5
    (2.891321047, 0.139, None),
    (7.178894173, 0.398, (1.545, 55.96)),
    (-12.92777333, 0.562, None),
    (-2.969752208, 0.613, (1.545, 55.96)),
    (-0.900031851, 0.1, None),  # 10
    (2.875093291, 0.516, (1.545, 55.96)),
    (0.8172137, 0.699, None),
    (0.0, 0.42, (1.517, 64.13)),
    (0.0, 0.693, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-10.50716, 8.406016e-02, -2.11193e-01, 7.984912e-01, -2.42267e+00, 4.428146e+00, -4.795584e+00, 2.819646e+00, -7.039639e-01),
    3: (52.33785, -1.360998e-01, 3.590191e-01, -1.589497e+00, 3.784241e+00, -5.550866e+00, 4.887902e+00, -2.383896e+00, 4.92811e-01),
    5: (-89.99769, -1.984541e-01, 1.899798e-01, -8.185793e-01, 1.851635e+00, -2.500364e+00, 2.092999e+00, -1.02698e+00, 2.270717e-01),
    6: (-41.6556, -4.129752e-02, -1.087355e-03, 4.790538e-02, -3.45907e-01, 7.634841e-01, -7.825924e-01, 3.798208e-01, -7.092157e-02),
    7: (-13.87658, -1.94607e-01, 4.848715e-01, -8.271808e-01, 9.405804e-01, -6.883561e-01, 2.87657e-01, -5.115591e-02, 5.512476e-04),
    8: (-90.0, -1.701503e-01, 2.183325e-01, -3.019675e-01, 3.019432e-01, -1.538327e-01, -8.608696e-03, 4.502694e-02, -1.274937e-02),
    9: (1.454453, -1.398141e-01, 1.437041e-01, -1.943299e-01, 1.686727e-01, -4.524651e-02, -1.657459e-02, 1.259017e-02, -2.202555e-03),
    10: (-1.961938, 5.551032e-03, -5.643249e-02, 1.749267e-02, -2.029441e-02, 4.074131e-02, -2.199426e-02, 4.557034e-03, -3.186905e-04),
    11: (-89.99959, 4.662808e-02, -8.786029e-02, 5.843536e-02, -2.260799e-02, 5.158518e-03, -6.796961e-04, 4.797133e-05, -1.4087e-06),
    12: (-4.732031, -4.003649e-02, 9.095735e-03, -1.468344e-03, 1.590155e-04, -3.378284e-05, 6.754536e-06, -6.405964e-07, 2.193175e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
