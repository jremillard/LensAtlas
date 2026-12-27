"""US10234657B1/embodiment-2: miniature camera lens, 7 elements, 3.63 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.63 / 1.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.28, None),  # 1: stop
    (1.903, 0.564, (1.73, 48.9)),
    (3.163, 0.021, None),
    (1.916, 0.188, (1.64, 22.4)),
    (1.5, 0.235, None),  # 5
    (6.39, 0.6, (1.544, 55.95)),
    (-3.158, 0.021, None),
    (-4.451, 0.23, (1.64, 22.4)),
    (-31.695, 0.321, None),
    (8.728, 0.3, (1.64, 22.4)),  # 10
    (11.46, 0.426, None),
    (4.014, 0.456, (1.544, 55.95)),
    (-4.831, 0.31, None),
    (3.687772, 0.25, (1.535, 56.1)),
    (1.019444, 0.298, None),  # 15
    (0.0, 0.21, (1.516, 64.16)),
    (0.0, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1854, 6.8923e-03, 5.4352e-05, 1.1546e-02, 3.36e-04, -2.1868e-02, 2.7972e-02, -1.0286e-02),
    3: (8.069, -3.6779e-01, 1.5251e+00, -4.0559e+00, 7.1642e+00, -8.1094e+00, 5.2777e+00, -1.4995e+00),
    4: (-1.0279, -5.5943e-01, 1.935e+00, -4.5571e+00, 7.3555e+00, -7.7573e+00, 4.7997e+00, -1.312e+00),
    5: (-0.24939, -1.9259e-01, 2.8486e-01, -9.5345e-02, -6.0389e-01, 1.2242e+00, -9.6594e-01, 2.8519e-01),
    6: (37.203, -3.4165e-02, 5.4536e-03, 2.9099e-02, -1.357e-01, 1.6734e-01, -1.0223e-01, 2.5767e-02),
    7: (7.0806, -2.8683e-01, 6.8703e-01, -1.3871e+00, 1.893e+00, -1.6292e+00, 8.04e-01, -1.7603e-01),
    8: (16.217, -3.2989e-01, 6.104e-01, -1.2034e+00, 1.5144e+00, -1.1275e+00, 4.5197e-01, -7.7249e-02),
    9: (2.8737, -1.2453e-01, 7.1961e-02, -1.6714e-01, 1.5112e-01, -6.3668e-02, 6.9259e-03, 1.3308e-03),
    10: (-69.092, -1.1335e-01, 6.6225e-02, 1.0369e-02, -1.2356e-01, 9.6785e-02, -2.3017e-02, 2.8911e-04),
    11: (-61.742, -1.3936e-01, -9.1494e-03, 1.9999e-01, -2.782e-01, 1.7596e-01, -5.1974e-02, 5.8134e-03),
    12: (-1.0754, 1.0841e-01, -2.8978e-01, 2.2962e-01, -1.0748e-01, 2.8841e-02, -4.568e-03, 3.5681e-04),
    13: (-66.676, 3.1022e-01, -4.6023e-01, 3.1689e-01, -1.2641e-01, 2.9125e-02, -3.5484e-03, 1.719e-04),
    14: (-6.8455, -2.7213e-01, 2.1891e-02, 5.5724e-02, -2.5269e-02, 4.8168e-03, -4.3792e-04, 1.5511e-05),
    15: (-4.5511, -1.9265e-01, 9.2617e-02, -2.5997e-02, 4.0022e-03, -3.2428e-04, 1.2923e-05, -2.0016e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
