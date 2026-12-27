"""US8760776B2/embodiment-9: miniature camera lens, 4 elements, 2.68 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.68 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.0979, 0.489, (1.544, 55.9)),
    (-10.3951, 0.061, None),
    (-100.0, 0.246, (1.634, 23.8)),
    (2.15533, 0.419, None),  # 5
    (-1.38855, 0.441, (1.544, 55.9)),
    (-0.6247, 0.029, None),
    (6.9909, 0.435, (1.544, 55.9)),
    (0.80794, 0.3, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.394608, 4.14793e-03, -3.40978e-02, -4.52248e-02, -1.19632e+00, 0.0, 0.0, 0.0),
    3: (10.0, 3.05774e-02, -1.65968e+00, 2.82579e+00, -2.10765e+00, 0.0, 0.0, 0.0),
    4: (10.0, 1.56358e-01, -1.72785e+00, 1.39105e+00, 6.09007e+00, -7.30986e+00, 0.0, 0.0),
    5: (7.51887, 2.56841e-01, -9.83682e-01, 1.46537e+00, 0.0, 0.0, 0.0, 0.0),
    6: (-5.92194, 1.978e-02, -5.59768e-01, 2.40564e+00, -5.42063e+00, 4.14466e+00, 3.1945e+00, -7.48152e+00),
    7: (-3.56023, -2.78827e-01, 3.74186e-01, -1.83543e-01, 4.00056e-01, 1.75407e-01, -8.37997e-01, 3.41791e-01),
    8: (-13.262, -3.0578e-01, 1.9435e-01, -7.18592e-03, -1.17461e-02, -4.58997e-03, 1.61447e-03, 3.06477e-04),
    9: (-9.1754, -2.37814e-01, 1.68099e-01, -1.07037e-01, 3.35974e-02, 3.21565e-04, -3.75036e-03, 8.98165e-04),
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
