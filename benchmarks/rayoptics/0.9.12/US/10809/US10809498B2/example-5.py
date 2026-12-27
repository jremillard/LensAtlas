"""US10809498B2/example-5: wide-angle lens, 6 elements, 1.87 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.87 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.899, 0.299, (1.5371, 59.7)),  # 1
    (1.01, 0.687, None),
    (1.399, 0.393, (1.5371, 59.7)),  # 3: stop
    (5.671, 0.029, None),
    (1.84, 0.516, (1.5371, 59.7)),  # 5
    (-1.275, 0.177, None),
    (-0.708, 0.266, (1.6689, 21.9)),
    (-1.851, 0.032, None),
    (1.241, 0.681, (1.5371, 59.7)),
    (18.312, 0.381, None),  # 10
    (8.642, 0.25, (1.6689, 21.9)),
    (2.195, 0.1, None),
    (0.0, 0.21, (1.5187, 64)),
    (0.0, 0.681, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.653e-02, 1.475e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.172e-01, -4.719e-01, -1.271e+00, 7.252e+00, -4.716e+01, 8.297e+01, -4.233e+01),
    4: (0.0, -8.475e-01, 1.157e+00, -1.704e+01, 9.422e+01, -2.784e+02, 4.484e+02, -2.976e+02),
    5: (0.0, -6.486e-01, 2.962e-01, -5.342e+00, 2.177e+01, -3.851e+01, 9.067e+01, -1.134e+02),
    6: (0.0, 1.59e-01, -9.603e-01, -4.531e+00, 3.294e+01, -8.91e+01, 1.311e+02, -8.574e+01),
    7: (0.0, 1.607e+00, -4.07e+00, 6.307e-01, 3.769e+01, -7.785e+01, 2.464e+01, 4.828e+01),
    8: (0.0, 6.198e-01, -2.333e+00, 5.917e+00, -6.294e+00, 1.836e+00, 9.901e-01, -4.126e-01),
    9: (0.0, -6.163e-01, 7.513e-01, -9.83e-01, 9.071e-01, -6.065e-01, 2.484e-01, -4.92e-02),
    10: (0.0, 1.14e-01, -3.734e-01, 3.935e-01, -2.863e-01, 1.449e-01, -5.654e-02, 1.106e-02),
    11: (0.0, -1.556e-01, 1.694e-02, -6.489e-01, 1.182e+00, -8.595e-01, 2.847e-01, -3.569e-02),
    12: (0.0, -1.967e-01, -9.924e-02, 1.109e-01, -2.341e-02, -5.393e-03, 2.647e-03, -2.682e-04),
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
