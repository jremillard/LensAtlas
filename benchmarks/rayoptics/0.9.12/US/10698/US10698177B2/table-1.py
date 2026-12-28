"""US10698177B2/table-1: camera lens, 5 elements, 11 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.013, None),  # 1: stop
    (2.391, 1.361, (1.515, 56.96)),
    (7.069, 0.05, None),
    (4.779, 0.625, (1.515, 56.96)),
    (-52.173, 0.05, None),  # 5
    (-20.272, 0.262, (1.64, 23.53)),
    (4.707, 1.966, None),
    (-2.894, 0.342, (1.544, 55.95)),
    (-20.141, 0.661, None),
    (17.468, 0.633, (1.64, 23.53)),  # 10
    (-169.172, 0.05, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 2.79, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0136, -2.05e-03, -9.63e-05, -6.15e-05, 0.0, 0.0, 0.0),
    3: (0.0, 2.83e-03, -5.11e-03, 1.12e-03, 0.0, 0.0, 0.0),
    4: (1.59, 7.31e-03, -8.97e-03, 7.07e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.36e-03, -5.51e-03, 7.25e-04, 0.0, 0.0, 0.0),
    6: (0.0, 1.88e-02, -3.86e-03, -8.51e-04, 4.34e-04, 0.0, 0.0),
    7: (8.31, 2.93e-02, -5.13e-04, -3.53e-03, 5.93e-04, 0.0, 0.0),
    8: (0.0, 8.69e-02, -5.99e-02, 1.38e-02, -5.17e-03, 8.14e-04, 0.0),
    9: (0.0, 9.79e-02, -3.02e-02, -4.79e-03, 3.26e-03, -4.13e-04, 0.0),
    10: (0.0, -1.4e-02, 1.28e-02, -1.24e-03, -5.24e-04, 1.54e-04, -1.3e-05),
    11: (0.0, -2.69e-02, 1.07e-02, -2.79e-03, 9.67e-04, -1.71e-04, 9.89e-06),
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
