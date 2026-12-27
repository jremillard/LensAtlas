"""US7688523B2/example-3: miniature camera lens, 4 elements, 5.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.57 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (3.39, 1.24, (1.5318, 56)),
    (-2.989, 0.17, None),
    (-10.878, 0.47, (1.6147, 25.6)),
    (3.053, 1.08, None),  # 5
    (3.619, 0.69, (1.6147, 25.6)),
    (4.031, 0.78, None),
    (1.851, 0.94, (1.5318, 56)),
    (1.673, 0.8, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.540576, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.318429, -1.90092e-02, -5.39922e-03, -3.17975e-03, 0.0, 0.0),
    3: (-4.93029, -3.03876e-02, 9.08308e-03, -5.20785e-03, 0.0, 0.0),
    4: (23.453, -1.77127e-02, 4.01389e-02, -1.36954e-02, 1.56885e-03, 0.0),
    5: (1.11576, -3.7251e-02, 3.52832e-02, -1.4415e-02, 4.59146e-03, -8.53552e-04),
    6: (-3.27157, -5.92665e-03, 2.12996e-03, -7.82401e-04, 9.8452e-05, -4.129e-06),
    7: (-30.0, 3.65544e-03, 3.64588e-04, -4.98027e-04, 7.1896e-05, -3.829e-06),
    8: (-4.28092, -2.78486e-02, 1.11491e-03, 9.4929e-05, 5.477e-06, -1.149e-06),
    9: (-3.4825, -2.19776e-02, 2.26234e-03, -2.40437e-04, 1.5191e-05, -3.62e-07),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
