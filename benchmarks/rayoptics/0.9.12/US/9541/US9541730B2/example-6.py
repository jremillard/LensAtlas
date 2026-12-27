"""US9541730B2/example-6: miniature camera lens, 7 elements, 7.33 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.33 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-44.829, 0.512, (1.5346, 56.1)),  # 1: stop
    (-6.136, 0.02, None),
    (5.874, 0.214, (1.6355, 24)),
    (4.901, 0.293, None),
    (37.489, 0.298, (1.6355, 24)),  # 5
    (23.846, 0.256, None),
    (4.515, 0.669, (1.5346, 56.1)),
    (41.011, 1.923, None),
    (5.751, 0.51, (1.6355, 24)),
    (5.095, 0.607, None),  # 10
    (8.203, 1.236, (1.5346, 56.1)),
    (5.378, 0.995, None),
    (36.754, 0.547, (1.5346, 56.1)),
    (3.631, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.282, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.873e-02, -1.109e-02, -4.57e-03, 5.137e-04, 3.727e-03, 1.298e-03, -1.706e-03),
    2: (0.0, -8.151e-02, 2.883e-02, -4.255e-03, -2.454e-03, -6.209e-04, 1.801e-04, 1.428e-03),
    3: (0.0, -7.671e-02, 4.679e-02, -1.249e-02, -3.5e-03, 9.848e-04, 8.817e-04, -2.798e-04),
    4: (0.0, -4.097e-02, 2.46e-02, -6.438e-03, -3.589e-03, 2.222e-04, -1.119e-04, 2.542e-04),
    5: (0.0, -6.469e-02, 1.564e-02, 2.618e-03, -8.544e-04, -7.128e-04, -6.448e-05, 2.675e-04),
    6: (0.0, -4.461e-02, 6.629e-04, 3.31e-03, 3.01e-04, -2.561e-04, 4.397e-05, -1.793e-07),
    7: (0.0, 5.814e-03, -1.035e-02, 4.677e-03, -1.371e-04, -2.909e-03, 1.885e-03, -4.024e-04),
    8: (0.0, -7.255e-03, 1.787e-03, -8.541e-04, -3.526e-03, 2.579e-03, -7.317e-04, 5.89e-05),
    9: (0.0, -2.248e-02, 5.783e-04, -2.28e-03, -4.753e-04, 7.297e-04, -2.31e-04, 2.496e-05),
    10: (0.0, -1.82e-02, -1.371e-03, -3.74e-06, 2.744e-05, 1.287e-05, 2.924e-06, -6.523e-07),
    11: (0.0, -2.33e-02, 9.404e-04, 1.272e-04, 1.381e-06, 8.022e-07, 2.478e-07, -7.384e-08),
    12: (0.0, -1.368e-02, -5.267e-04, 2.149e-05, 6.717e-06, -9.85e-07, -1.166e-07, 1.921e-08),
    13: (0.0, -4.044e-02, 8.363e-03, -1.297e-03, 1.043e-04, -1.196e-05, 1.664e-06, -7.712e-08),
    14: (0.0, -4.735e-02, 8.446e-03, -1.735e-03, 2.391e-04, -2.016e-05, 9.641e-07, -2.056e-08),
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
