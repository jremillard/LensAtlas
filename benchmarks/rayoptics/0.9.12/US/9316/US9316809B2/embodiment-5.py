"""US9316809B2/embodiment-5: miniature camera lens, 4 elements, 2.8 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.8 / 2.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.128, None),  # 1: stop
    (1.306, 0.659, (1.544, 55.9)),
    (-10.09, 0.227, None),
    (-1.002, 0.338, (1.634, 23.8)),
    (-0.8, 0.144, None),  # 5
    (-1.32, 0.408, (1.634, 23.8)),
    (0.0, 0.206, None),
    (1.104, 0.568, (1.535, 55.7)),
    (1.057, 0.45, None),
    (0.0, 0.175, (1.517, 64.2)),  # 10
    (0.0, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5129, 2.8558e-02, 3.5112e-02, -7.8922e-01, 1.4215e+00, -5.7288e-01, -3.9443e+00, 3.1711e+00),
    3: (-37.931, -2.4625e-01, -6.2599e-01, 1.4205e+00, -3.9616e+00, 1.0338e+01, -1.3716e+01, 6.1682e+00),
    4: (-2.1436, -6.5474e-02, -5.2105e-01, 4.1057e+00, -8.4082e+00, 1.1251e+01, -1.0601e+01, 4.734e+00),
    5: (-5.9982, 2.735e-01, -6.1322e-01, 2.072e+00, -5.8726e-01, -3.407e+00, 4.9886e+00, -2.0533e+00),
    6: (-23.677, 9.412e-01, -3.4881e+00, 7.9043e+00, -1.2193e+01, 1.104e+01, -4.7636e+00, 3.5024e-01),
    7: (-1.0, 1.2293e-01, -2.8911e-01, 4.0318e-01, -4.1189e-01, 2.5872e-01, -8.7395e-02, 1.1735e-02),
    8: (-9.122, -2.0233e-01, 7.9213e-02, -2.1769e-03, -8.3816e-04, -2.0127e-03, 7.8774e-04, -8.4295e-05),
    9: (-5.9058, -1.4542e-01, 9.6653e-02, -7.1235e-02, 3.8053e-02, -1.3144e-02, 2.5107e-03, -1.9442e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
