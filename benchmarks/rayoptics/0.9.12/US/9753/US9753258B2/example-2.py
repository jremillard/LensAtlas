"""US9753258B2/example-2: miniature camera lens, 6 elements, 7.17 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.17 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.699, None),  # 1: stop
    (3.245, 1.147, (1.544, 55.57)),
    (-99.0, 0.03, None),
    (3.792, 0.3, (1.635, 23.97)),
    (2.323, 0.686, None),  # 5
    (20.0, 0.701, (1.535, 55.66)),
    (-47.334, 0.368, None),
    (0.0, 0.802, (1.535, 55.66)),
    (0.0, 0.475, None),
    (-8.949, 0.666, (1.544, 55.57)),  # 10
    (-2.732, 0.03, None),
    (-19.039, 1.219, (1.614, 25.58)),
    (99.0, 0.524, None),
    (-99.0, 0.723, (1.535, 55.66)),
    (3.189, 0.34, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.801, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.947e-03, -4.505e-04, 1.258e-04, -6.339e-06, 0.0, 0.0, 0.0),
    3: (0.0, 2.585e-03, 8.311e-04, -2.373e-04, 1.756e-05, 0.0, 0.0, 0.0),
    4: (0.0, -4.119e-02, 1.244e-02, -2.363e-03, 1.869e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.92e-02, 1.294e-02, -2.557e-03, 1.783e-04, 4.914e-06, 0.0, 0.0),
    6: (0.0, -2.655e-03, -1.884e-03, 3.915e-04, -8.979e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.256e-02, -6.177e-04, -8.713e-06, 1.463e-05, 0.0, 0.0, 0.0),
    8: (0.0, -2.199e-02, -3.426e-04, 2.741e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.72e-02, -1.046e-03, 1.767e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.034e-02, 3.37e-03, -9.397e-04, 5.903e-05, 0.0, 0.0, 0.0),
    11: (-1.704, 3.167e-03, 2.014e-03, -5.353e-04, 4.149e-05, 0.0, 0.0, 0.0),
    12: (0.0, 4.398e-03, -3.017e-04, -1.042e-03, 3.045e-04, -4.088e-05, 2.086e-06, 0.0),
    13: (0.0, 5.327e-03, -4.174e-03, 8.852e-04, -1.142e-04, 8.88e-06, -3.822e-07, 7.074e-09),
    14: (0.0, -2.625e-02, 1.062e-03, 3.872e-04, -5.232e-05, 2.682e-06, -5.775e-08, 3.502e-10),
    15: (-7.085, -1.987e-02, 2.523e-03, -2.293e-04, 1.391e-05, -4.719e-07, 6.572e-09, 0.0),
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
