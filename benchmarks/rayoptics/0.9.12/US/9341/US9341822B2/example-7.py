"""US9341822B2/example-7: miniature camera lens, 6 elements, 5.59 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.59 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.543, 0.343, (1.5346, 56.1)),  # 1
    (2.557, 0.108, None),  # 2: stop
    (2.573, 0.693, (1.5346, 56.1)),
    (-3.368, 0.046, None),
    (24.576, 0.25, (1.6355, 24)),  # 5
    (3.17, 0.674, None),
    (-1.708, 0.423, (1.5346, 56.1)),
    (-1.798, 0.348, None),
    (2.535, 0.509, (1.6142, 26)),
    (2.44, 0.544, None),  # 10
    (-2.749, 0.405, (1.5346, 56.1)),
    (-6.157, 0.04, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.484, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.425e-02, -5.731e-03, -6.587e-02, 5.014e-02, -1.499e-03, -1.475e-02, 4.102e-03),
    2: (0.0, -8.546e-02, -9.353e-02, -1.739e-02, 2.901e-02, 5.224e-02, -5.801e-02, 1.399e-02),
    3: (0.0, 3.398e-02, -5.949e-02, 3.317e-03, 6.791e-03, 1.762e-02, -1.621e-02, -2.591e-03),
    4: (0.0, 2.275e-02, -4.423e-03, 1.566e-03, -2e-02, 5.082e-03, 5.211e-04, -1.366e-04),
    5: (0.0, -1.541e-01, 3.068e-02, 2.597e-03, 3.4e-03, 1.51e-02, -8.697e-03, 3.304e-03),
    6: (0.0, -1.499e-01, 3.668e-02, -2.46e-03, 3.961e-04, -4.229e-03, 7.933e-03, -1.968e-03),
    7: (0.0, 1.518e-01, -9.269e-02, 6.624e-02, -7.946e-02, 5.477e-02, -2.393e-02, 3.482e-03),
    8: (0.0, 6.958e-02, 2.231e-02, -2.553e-03, 3.319e-03, -5.11e-03, 1.803e-03, 2.276e-05),
    9: (0.0, -1.701e-01, 3.174e-02, 2.149e-03, -7.002e-03, 1.417e-03, 2.06e-04, -6.997e-05),
    10: (0.0, -1.692e-01, 4.425e-02, -1.136e-02, 1.114e-03, 2.619e-04, -6.733e-05, 3.353e-06),
    11: (0.0, -1.72e-02, 1.657e-02, -3.265e-03, 5.669e-04, -7.87e-05, 2.75e-06, 3.348e-07),
    12: (0.0, -2.717e-02, 2.082e-02, -5.708e-03, 5.634e-04, 1.272e-05, -5.969e-06, 2.546e-07),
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
