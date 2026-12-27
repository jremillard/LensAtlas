"""US10067313B2/example-2: miniature camera lens, 7 elements, 3.37 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.37 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.687, 0.36, (1.5346, 56.1)),  # 1
    (2.08, 0.081, None),  # 2: stop
    (2.069, 0.627, (1.5346, 56.1)),
    (-2.335, 0.012, None),
    (-12.711, 0.25, (1.6355, 24)),  # 5
    (2.963, 0.337, None),
    (-1.851, 0.511, (1.5346, 56.1)),
    (-1.255, 0.036, None),
    (14.291, 0.415, (1.6355, 24)),
    (11.555, 0.06, None),  # 10
    (5.14, 0.303, (1.5346, 56.1)),
    (3.728, 0.151, None),
    (-9.215, 0.292, (1.5346, 56.1)),
    (2.376, 0.14, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.035e-01, 1.546e-01, -6.963e-01, 8.976e-01, -4.726e-01, -1.734e-01, 2.316e-01),
    2: (0.0, -2.43e-01, 3.61e-01, -3.129e+00, 7.06e+00, -4.768e+00, -2.712e+00, 3.926e+00),
    3: (0.0, -1.037e-01, -2.199e-01, -6.181e-01, 1.739e+00, -6.029e-01, -5.764e-01, 4.109e-01),
    4: (0.0, -1.993e-01, 1.142e-02, 4.385e-02, 5.225e-01, -7.827e-01, 1.273e-02, 4.693e-01),
    5: (0.0, -2.463e-01, -5.153e-01, 1.901e+00, -2.25e+00, 7.89e-01, 7.249e-01, -4.881e-01),
    6: (0.0, -9.455e-03, -4.924e-01, 1.27e+00, -1.695e+00, 8.868e-01, 9.271e-02, -1.255e-01),
    7: (0.0, 2.488e-01, -9.798e-02, 1.387e-01, -5.087e-02, -4.688e-01, 4.874e-01, -1.679e-01),
    8: (0.0, 1.703e-01, 6.899e-02, 1.171e-01, -6.243e-02, -1.388e-02, -3.738e-03, 7.153e-03),
    9: (0.0, -1.639e-01, 1.073e-01, -8.969e-02, 9.542e-03, -4.894e-03, -4.582e-03, 4.992e-03),
    10: (0.0, -1.5e-01, 5.422e-02, -2.166e-02, -9.624e-03, 1.901e-03, 7.129e-04, 6.232e-04),
    11: (0.0, -2.03e-01, 2.297e-03, 2.201e-02, 2.78e-04, 6.385e-04, -7.657e-05, -2.699e-04),
    12: (0.0, -1.577e-01, 2.996e-02, 2.442e-03, -2.418e-03, -2.139e-04, 1.344e-04, 1.979e-05),
    13: (0.0, -9.538e-02, 9.84e-02, -4.715e-02, 1.099e-02, -3.581e-03, 1.355e-03, -1.798e-04),
    14: (0.0, -2.024e-01, 1.307e-01, -6.82e-02, 2.474e-02, -5.882e-03, 7.922e-04, -4.563e-05),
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
