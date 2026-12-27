"""USRE46747E/embodiment-3: miniature camera lens, 5 elements, 2.79 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.79 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.175, None),  # 1: stop
    (0.9659, 0.372, (1.544, 55.9)),
    (2.88082, 0.094, None),
    (5.2971, 0.23, (1.634, 23.8)),
    (2.08842, 0.189, None),  # 5
    (5.6346, 0.288, (1.544, 55.9)),
    (-4.9886, 0.222, None),
    (-1.38308, 0.246, (1.634, 23.8)),
    (-1.52027, 0.424, None),
    (0.76689, 0.306, (1.535, 56.3)),  # 10
    (0.47436, 0.4, None),
    (0.0, 0.1, (1.516, 64.1)),
    (0.0, 0.203, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.152053, 1.50035e-02, 3.0748e-02, -1.47997e-01, 1.07999e+00, -2.11199e+00, 6.571e-01, 0.0),
    3: (-22.7286, -3.72892e-01, 5.50794e-01, -1.12422e+00, 4.61048e+00, -4.21752e-01, -1.61825e-01, 0.0),
    4: (-29.5852, -8.14815e-01, 1.11088e+00, 2.23095e+00, -1.35747e+00, -4.3011e-01, 2.7084e-01, 0.0),
    5: (-26.1302, -2.44773e-01, 1.36473e+00, -1.91585e+00, 5.41594e+00, -1.71019e-01, 1.98721e-01, 0.0),
    6: (-13.8343, -1.74641e-01, -2.75602e-01, 9.60878e-01, -1.67591e+00, -3.03776e+00, 5.8656e+00, -3.70216e+00),
    7: (-28.6726, 4.94268e-02, -4.38237e-01, 7.7059e-01, -3.49464e-01, -2.54616e-01, 1.61846e-03, -2.26714e-01),
    8: (-9.73941, 9.6334e-02, -1.30494e+00, 2.12276e+00, -9.31429e-01, 2.45176e-01, -1.92494e-01, 0.0),
    9: (-0.133029, 2.4038e-01, -4.26133e-01, 1.74055e-01, 4.09076e-01, -9.4619e-02, -3.27985e-01, 1.51163e-01),
    10: (-13.2978, -3.73738e-01, 1.85615e-01, -5.3697e-02, 9.10557e-03, 4.96456e-03, -3.14677e-03, 4.645e-04),
    11: (-6.01898, -1.78979e-01, 8.53388e-02, -3.49683e-02, 9.87231e-03, -2.30035e-03, 2.73973e-04, 0.0),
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
