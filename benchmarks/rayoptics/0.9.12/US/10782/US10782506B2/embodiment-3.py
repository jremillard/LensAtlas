"""US10782506B2/embodiment-3: miniature camera lens, 6 elements, 1.12 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.12 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.964, 0.5, (1.545, 56)),  # 1
    (2.616, 1.036, None),
    (-1.475, 0.798, (1.56, 45)),
    (-1.631, 0.082, None),
    (1.58, 0.364, (1.545, 56)),  # 5
    (-4.498, -0.026, None),
    (0.0, 0.333, None),  # 7: stop
    (-100.0, 0.884, (1.545, 56)),
    (-0.606, 0.08, None),
    (-0.356, 0.22, (1.688, 18.7)),  # 10
    (-0.935, 0.114, None),
    (0.648, 0.271, (1.639, 23.5)),
    (0.89, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.444, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.97556, 8.6072e-02, -2.1978e-02, 2.8381e-03, -1.5018e-04, 0.0),
    2: (0.86927, 1.1879e-01, 3.7734e-02, 1.7197e-02, -1.2846e-02, 0.0),
    3: (-1.0256, -4.5856e-03, -4.6693e-02, 1.7391e-01, -8.7496e-02, 0.0),
    4: (2.1482, 1.498e-01, 1.733e-01, -4.504e-02, 5.0967e-01, 0.0),
    5: (3.253, -1.6627e-01, -2.6848e-01, 2.0968e-01, 0.0, 0.0),
    6: (49.995, -1.7469e-01, -8.1279e-02, 9.1083e-02, 2.5621e+00, 0.0),
    8: (-17.021, -3.08e-01, 6.0083e-01, -5.0777e+00, 8.8068e+00, 0.0),
    9: (-1.767, 6.018e-01, -4.4538e+00, 9.3229e+00, -8.9467e+00, 3.9855e+00),
    10: (-2.949, -5.8803e-01, 2.3192e+00, -7.0469e+00, 1.2369e+01, -7.9835e+00),
    11: (-3.146, -1.8358e-01, 1.7277e+00, -2.9542e+00, 2.4271e+00, -8.2578e-01),
    12: (-5.918, -2.7177e-01, 7.3054e-02, 1.4393e-02, 1.2347e-02, -7.915e-03),
    13: (-1.805, -6.1247e-01, 6.0525e-01, -5.1498e-01, 2.5819e-01, -5.0153e-02),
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
