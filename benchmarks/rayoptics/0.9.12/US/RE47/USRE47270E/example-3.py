"""USRE47270E/example-3: miniature camera lens, 5 elements, 3.75 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.75 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.469, 0.529, (1.5346, 56)),  # 1: stop
    (17.604, 0.057, None),
    (5.107, 0.311, (1.6142, 25.6)),
    (1.967, 0.416, None),
    (17.45, 0.397, (1.5346, 56)),  # 5
    (-30.875, 0.475, None),
    (-4.948, 0.355, (1.5346, 56)),
    (-5.213, 0.1, None),
    (1.293, 0.6, (1.5346, 56)),
    (1.078, 0.23, None),  # 10
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.679, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.828e-03, -3.6e-02, 9.073e-02, -1.009e-01, 0.0, 0.0, 0.0),
    2: (0.0, -3.033e-01, 7.653e-01, -9.313e-01, 4.154e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.902e-01, 1.046e+00, -1.308e+00, 6.546e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.685e-01, 5.385e-01, -6.571e-01, 3.751e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.018e-01, 1.608e-01, -1.86e-01, 1.964e-01, -4.17e-02, -8.252e-02, 7.45e-02),
    6: (0.0, -1.444e-01, 7.709e-02, -2.736e-01, 5.001e-01, -4.125e-01, 1.604e-01, -1.293e-02),
    7: (0.0, 3.633e-01, -4.604e-01, 3.078e-01, -1.143e-01, -4.492e-03, 1.475e-02, -2.511e-03),
    8: (0.0, 8.745e-02, 3.309e-02, -7.145e-02, 3.112e-02, -7.667e-03, 1.606e-03, -2.108e-04),
    9: (-1.169, -4.523e-01, 2.282e-01, -5.435e-02, 2.186e-03, 1.437e-03, -1.637e-04, -1.044e-05),
    10: (-3.124, -2.106e-01, 1.146e-01, -4.588e-02, 1.135e-02, -1.663e-03, 1.403e-04, -6.224e-06),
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
