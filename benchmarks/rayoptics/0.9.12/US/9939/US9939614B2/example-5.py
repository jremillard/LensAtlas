"""US9939614B2/example-5: miniature camera lens, 6 elements, 5.24 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.24 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.172, 0.769, (1.5346, 56.1)),  # 1
    (4.25, 0.239, None),  # 2: stop
    (5.836, 0.522, (1.5346, 56.1)),
    (-3.421, 0.064, None),
    (-2.186, 0.459, (1.6355, 23.9)),  # 5
    (-4.857, 0.272, None),
    (1.936, 0.443, (1.5346, 56.1)),
    (1.719, 0.701, None),
    (100.0, 0.3, (1.5346, 56.1)),
    (3.123, 0.097, None),  # 10
    (4.309, 1.017, (1.6142, 26)),
    (5.968, 0.119, None),
    (0.0, 0.238, (1.5168, 64.2)),
    (0.0, 0.768, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.088e-02, -1.023e-02, -8.691e-03, 9.684e-03, -1.055e-02, 5.032e-03, -6.71e-04),
    2: (0.0, -6.691e-02, -2.916e-02, -8.868e-03, 1.548e-02, 3.994e-02, -4.925e-02, 1.734e-02),
    3: (0.0, -7.488e-02, -1.912e-02, -6.041e-02, 1.502e-01, -7.925e-02, 1.589e-03, 7e-03),
    4: (0.0, -1.569e-02, -7.574e-02, 1.218e-01, -9.81e-02, 9.445e-03, 2.847e-02, -1.049e-02),
    5: (0.0, 1.285e-01, -1.224e-01, 1.366e-01, -1.031e-01, -2.725e-02, 8.106e-02, -2.887e-02),
    6: (0.0, 5.791e-02, -2.348e-02, 2.772e-03, 4.828e-03, -9.735e-03, 1.406e-02, -3.998e-03),
    7: (0.0, -1.189e-01, 5.063e-03, -1.046e-02, 1.359e-03, -9.423e-04, 3.641e-03, -1.316e-03),
    8: (0.0, -8.514e-02, -9.069e-03, 5.478e-04, 1.167e-03, 8.254e-05, -5.007e-05, -4.482e-05),
    9: (0.0, -5.123e-02, 3.968e-03, -1.517e-03, -3.192e-04, 9.384e-05, 3.503e-06, 4.323e-05),
    10: (0.0, -1.11e-01, 2.878e-02, -8.182e-03, 1.074e-03, 5.791e-05, 3.028e-05, -2.305e-05),
    11: (0.0, -9.515e-02, 1.817e-02, -1.045e-03, 1.014e-04, -1.021e-04, 2.363e-05, -8.053e-06),
    12: (0.0, -4.547e-02, 5.453e-03, -2.136e-04, -5.78e-05, 7.868e-06, -6.854e-07, 2.237e-08),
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
