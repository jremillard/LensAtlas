"""US9448386B2/example-5: miniature camera lens, 7 elements, 8.23 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 8.23 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.001, 1.363, (1.5346, 56.1)),  # 1
    (35.292, 0.152, None),  # 2: stop
    (13.633, 0.509, (1.6355, 24)),
    (3.623, 0.056, None),
    (3.901, 0.75, (1.5346, 56.1)),  # 5
    (20.46, 1.063, None),
    (-3.905, 0.285, (1.6355, 24)),
    (-4.397, 0.083, None),
    (21.531, 1.014, (1.6355, 24)),
    (15.822, 0.319, None),  # 10
    (4.348, 1.181, (1.5346, 56.1)),
    (5.641, 0.781, None),
    (6.246, 1.537, (1.6355, 24)),
    (3.481, 0.44, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 15
    (0.0, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.574e-03, 5.572e-05, -1.146e-04, 4.563e-06, 4.723e-07, -5.047e-08, -1.997e-08),
    2: (0.0, 1.329e-02, -1.471e-02, 5.143e-03, -9.126e-04, 5.367e-05, 6.015e-06, -8.135e-07),
    3: (0.0, 1.603e-02, -2.04e-02, 7.418e-03, -1.305e-03, 9.477e-05, 1.43e-06, -4.258e-07),
    4: (0.0, 4.026e-03, -1.28e-02, 3.416e-03, -3.539e-04, 1.335e-06, -3.641e-07, 2.086e-07),
    5: (0.0, 1.803e-03, -4.3e-03, 1.32e-03, -1.243e-04, -1.962e-07, 1.021e-06, -3.326e-08),
    6: (0.0, -2.484e-03, 1.224e-03, 9.914e-04, -3.372e-04, 2.765e-05, 5.27e-06, -8.886e-07),
    7: (0.0, -1.188e-02, 1.765e-03, 1.543e-05, -2.385e-05, -1.347e-05, 1.447e-06, 2.9e-07),
    8: (0.0, -1.309e-02, 2.037e-03, -4.695e-05, -5.699e-07, -2.191e-06, -2.017e-06, 6.334e-07),
    9: (0.0, -5.313e-03, -5.971e-04, 5.06e-05, -8.367e-06, -2.573e-07, 1.203e-07, -1.622e-08),
    10: (0.0, -8.34e-03, -1.896e-04, 5.416e-05, -4.072e-06, 2.098e-07, -2.675e-10, -8.739e-10),
    11: (0.0, -1.125e-02, -2.212e-05, 2.165e-06, 5.092e-07, -5.409e-09, 4.063e-10, -9.054e-11),
    12: (0.0, -5.146e-03, -3.399e-04, 3.516e-05, -1.702e-06, 3.409e-08, 1.156e-10, -1.44e-11),
    13: (0.0, -2.129e-02, 1.361e-03, -3.313e-05, -1.711e-08, 5.519e-09, 2.89e-11, 3.019e-12),
    14: (-5.675, -8.164e-03, 4.582e-04, -1.68e-05, 2.931e-07, 1.156e-08, -6.697e-10, 9.002e-12),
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
