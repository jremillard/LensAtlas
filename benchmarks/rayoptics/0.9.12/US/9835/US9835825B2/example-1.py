"""US9835825B2/example-1: miniature camera lens, 6 elements, 4.84 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.84 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.147, 0.75, (1.5346, 56.1)),  # 1: stop
    (49.288, 0.05, None),
    (-252.142, 0.238, (1.6355, 23.9)),
    (3.152, 0.169, None),
    (2.624, 0.525, (1.5346, 56.1)),  # 5
    (29.514, 0.417, None),
    (-2.678, 0.514, (1.5346, 56.1)),
    (-3.001, 0.378, None),
    (4.012, 1.058, (1.6355, 23.9)),
    (3.387, 0.372, None),  # 10
    (12.192, 0.561, (1.5346, 56.1)),
    (3.435, 0.15, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.591, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -6.651e-03, 2.384e-03, -1.981e-02, 6.32e-03, 2.116e-03, -3.372e-03, 4.456e-04),
    2: (0.0, 1.57e-01, -4.937e-01, 5.793e-01, -3.66e-01, 1.02e-01, 2.016e-03, -5.193e-03),
    3: (0.0, 1.686e-01, -4.813e-01, 6.12e-01, -3.522e-01, 5.06e-02, 3.578e-02, -1.22e-02),
    4: (0.0, -5.766e-03, -9.325e-02, 1.702e-01, -8.656e-02, -8.893e-03, 2.077e-02, -4.651e-03),
    5: (0.0, -4.676e-02, -5.403e-02, 6.893e-02, -7.953e-02, 4.879e-02, -1.631e-02, 3.618e-03),
    6: (0.0, 5.094e-03, -1.147e-02, -3.057e-02, 1.582e-02, -1.131e-03, -3.552e-04, 5.587e-04),
    7: (0.0, -3.051e-02, 4.035e-02, -2.156e-02, 1.693e-03, 1.442e-03, 2.68e-03, -1.39e-03),
    8: (0.0, -1.234e-01, 1.093e-01, -6.345e-02, 2.248e-02, 1.499e-04, -2.408e-03, 3.863e-04),
    9: (0.0, -1.406e-01, 6.219e-02, -3.536e-02, 1.057e-02, 7.226e-04, -1.522e-03, 2.746e-04),
    10: (0.0, -6.282e-02, 4.731e-03, 1.11e-04, -1.409e-04, 1.992e-05, 3.762e-07, -1.462e-07),
    11: (0.0, -8.159e-02, 1.341e-02, -1.271e-04, -1.035e-04, 1.235e-06, 8.329e-07, -6.214e-08),
    12: (0.0, -8.376e-02, 1.603e-02, -1.408e-03, 8.565e-06, 4.676e-06, -8.489e-09, -1.595e-08),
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
