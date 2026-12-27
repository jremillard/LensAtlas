"""US9448386B2/example-2: miniature camera lens, 7 elements, 7.94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 7.94 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.557, 1.235, (1.5346, 56.1)),  # 1
    (32.077, 0.08, None),  # 2: stop
    (9.575, 0.371, (1.6355, 24)),
    (4.489, 0.077, None),
    (6.066, 0.648, (1.5346, 56.1)),  # 5
    (17.517, 0.976, None),
    (-3.765, 0.507, (1.6355, 24)),
    (-4.237, 0.047, None),
    (33.893, 0.818, (1.6355, 24)),
    (22.281, 1.062, None),  # 10
    (4.498, 1.09, (1.5346, 56.1)),
    (5.358, 0.679, None),
    (6.805, 1.03, (1.6355, 24)),
    (3.68, 0.44, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 15
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.726e-03, 1.683e-04, -1.209e-04, -4.321e-08, -4.405e-07, -1.069e-07, 8.333e-09),
    2: (0.0, 1.292e-02, -1.457e-02, 5.182e-03, -9.118e-04, 5.248e-05, 5.791e-06, -7.38e-07),
    3: (0.0, 1.456e-02, -2.055e-02, 7.42e-03, -1.295e-03, 9.758e-05, 1.604e-06, -6.025e-07),
    4: (0.0, 5.582e-03, -1.276e-02, 3.429e-03, -3.507e-04, 1.532e-06, -4.954e-07, 1.375e-07),
    5: (0.0, 4.583e-03, -3.932e-03, 1.338e-03, -1.251e-04, -5.2e-07, 9.596e-07, -4.592e-08),
    6: (0.0, -3.136e-03, 7.503e-04, 9.754e-04, -3.388e-04, 2.684e-05, 4.994e-06, -9.459e-07),
    7: (0.0, -1.232e-02, 1.82e-03, 3.482e-06, -2.652e-05, -1.373e-05, 1.425e-06, 2.744e-07),
    8: (0.0, -1.064e-02, 2.321e-03, -3.718e-06, 5.205e-06, -1.569e-06, -1.971e-06, 6.443e-07),
    9: (0.0, -8.793e-03, -6.347e-04, 8.162e-05, -7.303e-06, -6.511e-07, 1.035e-08, -4.041e-08),
    10: (0.0, -9.201e-03, -2.143e-05, 5.445e-05, -4.648e-06, 1.527e-07, -5.252e-09, -1.42e-09),
    11: (0.0, -9.386e-03, -3.833e-05, -1.706e-06, 4.515e-07, -2.894e-09, 6.35e-10, -7.863e-11),
    12: (0.0, -5.857e-03, -3.841e-04, 3.712e-05, -1.617e-06, 3.448e-08, 1.94e-11, -2.053e-11),
    13: (0.0, -2.058e-02, 1.357e-03, -3.344e-05, -2.4e-08, 5.287e-09, 2.116e-11, 2.673e-12),
    14: (-7.024, -7.543e-03, 4.526e-04, -1.72e-05, 2.88e-07, 1.156e-08, -6.712e-10, 8.883e-12),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
