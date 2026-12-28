"""US10698177B2/table-3: miniature camera lens, 5 elements, 8 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8 / 2.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.737, None),  # 1: stop
    (1.74, 0.991, (1.515, 56.96)),
    (5.144, 0.036, None),
    (3.477, 0.455, (1.515, 56.96)),
    (-37.963, 0.036, None),  # 5
    (-14.751, 0.19, (1.64, 23.53)),
    (3.425, 1.43, None),
    (-2.106, 0.249, (1.544, 55.95)),
    (-14.656, 0.481, None),
    (12.711, 0.46, (1.64, 23.53)),  # 10
    (-123.097, 0.036, None),
    (0.0, 0.11, (1.517, 64.17)),
    (0.0, 2.06, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0136, -5.31e-03, -4.72e-04, -5.7e-04, 0.0, 0.0, 0.0),
    3: (0.0, 7.34e-03, -2.51e-02, 1.04e-02, 0.0, 0.0, 0.0),
    4: (1.59, 1.9e-02, -4.4e-02, 6.55e-03, 0.0, 0.0, 0.0),
    5: (0.0, -3.54e-03, -2.7e-02, 6.72e-03, 0.0, 0.0, 0.0),
    6: (0.0, 4.87e-02, -1.89e-02, -7.88e-03, 7.59e-03, 0.0, 0.0),
    7: (8.31, 7.59e-02, -2.51e-03, -3.27e-02, 1.04e-02, 0.0, 0.0),
    8: (0.0, 2.26e-01, -2.94e-01, 1.28e-01, -9.04e-02, 2.69e-02, 0.0),
    9: (0.0, 2.54e-01, -1.48e-01, -4.44e-02, 5.7e-02, -1.36e-02, 0.0),
    10: (0.0, -3.63e-02, 6.27e-02, -1.15e-02, -9.17e-03, 5.08e-03, -8.09e-04),
    11: (0.0, -6.99e-02, 5.26e-02, -2.59e-02, 1.69e-02, -5.66e-03, 6.17e-04),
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
