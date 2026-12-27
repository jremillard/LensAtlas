"""US10067313B2/example-4: miniature camera lens, 7 elements, 3.37 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.37 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.74, 0.353, (1.5346, 56.1)),  # 1
    (2.078, 0.074, None),  # 2: stop
    (2.105, 0.642, (1.5346, 56.1)),
    (-2.421, 0.021, None),
    (-17.903, 0.25, (1.6355, 24)),  # 5
    (3.54, 0.331, None),
    (-1.594, 0.45, (1.5346, 56.1)),
    (-1.251, 0.058, None),
    (11.093, 0.445, (1.6355, 24)),
    (6.053, 0.07, None),  # 10
    (4.217, 0.319, (1.5346, 56.1)),
    (3.806, 0.129, None),
    (-25.224, 0.292, (1.5346, 56.1)),
    (2.369, 0.14, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.059e-01, 1.519e-01, -6.957e-01, 9.014e-01, -4.692e-01, -1.711e-01, 2.338e-01),
    2: (0.0, -2.42e-01, 3.601e-01, -3.128e+00, 7.058e+00, -4.769e+00, -2.705e+00, 3.941e+00),
    3: (0.0, -1.054e-01, -2.159e-01, -6.197e-01, 1.737e+00, -5.978e-01, -5.618e-01, 4.096e-01),
    4: (0.0, -1.99e-01, 1.66e-02, 5.257e-02, 5.262e-01, -7.864e-01, 7.137e-03, 4.777e-01),
    5: (0.0, -2.303e-01, -5.051e-01, 1.902e+00, -2.253e+00, 7.865e-01, 7.259e-01, -4.857e-01),
    6: (0.0, -1.269e-02, -4.889e-01, 1.274e+00, -1.695e+00, 8.861e-01, 8.995e-02, -1.334e-01),
    7: (0.0, 2.686e-01, -8.696e-02, 1.475e-01, -4.466e-02, -4.663e-01, 4.854e-01, -1.752e-01),
    8: (0.0, 1.76e-01, 7.701e-02, 1.205e-01, -6.102e-02, -1.408e-02, -5.581e-03, 3.934e-03),
    9: (0.0, -1.778e-01, 1.01e-01, -9.084e-02, 4.372e-03, -1.141e-02, -7.648e-03, 8.843e-03),
    10: (0.0, -1.619e-01, 4.96e-02, -2.249e-02, -9.49e-03, 2.128e-03, 8.518e-04, 6.754e-04),
    11: (0.0, -2.12e-01, 2.271e-03, 2.202e-02, 2.24e-04, 6.022e-04, -9.079e-05, -2.71e-04),
    12: (0.0, -1.486e-01, 2.966e-02, 2.301e-03, -2.471e-03, -2.36e-04, 1.248e-04, 1.563e-05),
    13: (0.0, -1.016e-01, 9.787e-02, -4.729e-02, 1.095e-02, -3.587e-03, 1.356e-03, -1.785e-04),
    14: (0.0, -2.04e-01, 1.305e-01, -6.819e-02, 2.475e-02, -5.881e-03, 7.921e-04, -4.569e-05),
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
