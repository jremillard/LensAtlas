"""US10036873B2/embodiment-6: wide-angle lens, 6 elements, 2.55 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.55 / 1.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (200.0, 0.402, (1.544, 55.9)),  # 1
    (-4.002, 0.03, None),
    (1.716, 0.261, (1.544, 55.9)),
    (1.623, 0.101, None),
    (0.0, 0.121, None),  # 5: stop
    (12.611, 0.464, (1.544, 55.9)),
    (-2.467, 0.111, None),
    (-5.926, 0.287, (1.66, 20.4)),
    (9.932, 0.279, None),
    (-3.932, 0.787, (1.544, 55.9)),  # 10
    (-0.639, 0.115, None),
    (4.542, 0.373, (1.544, 55.9)),
    (0.601, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.197, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 6.1337e-02, -3.1752e-02, 2.3606e-02, -1.0709e-02, 1.6416e-03, 0.0, 0.0),
    2: (-90.0, 4.3073e-02, -5.6019e-03, -1.0041e-02, 3.2719e-03, 0.0, 0.0, 0.0),
    3: (-1.5334, -1.0956e-01, -3.0265e-02, -2.7236e-01, 3.0534e-01, 0.0, 0.0, 0.0),
    4: (-9.8268, -1.229e-01, 1.9449e-02, -6.8603e-01, 1.3853e+00, 0.0, 0.0, 0.0),
    6: (-13.651, -8.17e-02, -7.6496e-02, 3.0056e-03, -5.8859e-02, 0.0, 0.0, 0.0),
    7: (1.8079, -4.9933e-01, 8.1342e-01, -1.7823e+00, 2.1184e+00, -1.4683e+00, 0.0, 0.0),
    8: (45.522, -8.6991e-01, 1.2814e+00, -2.6341e+00, 4.9707e+00, -7.523e+00, 5.4941e+00, 0.0),
    9: (8.2342, -4.9119e-01, 6.6911e-01, -8.7373e-01, 8.4704e-01, -7.4263e-01, 3.8734e-01, 0.0),
    10: (4.1903, -1.0203e-01, 3.4487e-01, -1.3107e+00, 2.7629e+00, -3.123e+00, 1.7673e+00, -3.8866e-01),
    11: (-4.1389, -4.3243e-01, 8.5561e-01, -1.3868e+00, 1.4026e+00, -7.7023e-01, 2.1752e-01, -2.5216e-02),
    12: (-66.851, -1.1215e-01, -6.8479e-02, 1.0995e-01, -6.0687e-02, 1.787e-02, -2.7184e-03, 1.6657e-04),
    13: (-4.5372, -1.1549e-01, 5.7505e-02, -2.071e-02, 4.5637e-03, -5.8702e-04, 3.5945e-05, -4.9213e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
