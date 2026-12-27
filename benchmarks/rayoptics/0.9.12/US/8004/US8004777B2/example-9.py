"""US8004777B2/example-9: miniature camera lens, 4 elements, 3.37 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.294, 0.88, (1.5305, 55.7)),
    (-2.63, 0.05, None),
    (5.205, 0.35, (1.632, 23.4)),
    (1.591, 0.57, None),  # 5
    (-3.902, 0.79, (1.5305, 55.7)),
    (-1.123, 0.24, None),
    (2.205, 0.4, (1.5305, 55.7)),
    (0.843, 0.6, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.389584, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.426143, -2.60659e-02, -5.10879e-02, 4.20774e-02, -4.83854e-02, 0.0),
    3: (-5.50299, -3.53091e-02, -3.5218e-02, 2.86581e-02, -2.69244e-02, 0.0),
    4: (-26.7865, -6.01801e-02, 5.92285e-02, -8.36401e-03, -1.80025e-04, 0.0),
    5: (-4.25797, 5.58734e-03, 4.35007e-02, -2.49291e-02, 1.13946e-02, 0.0),
    6: (3.13377, 3.79419e-02, -1.03506e-01, 1.24056e-01, -5.01954e-02, 0.0),
    7: (-2.04853, 1.66745e-02, -4.62444e-02, 1.91155e-02, 1.8207e-02, -6.53722e-03),
    8: (-29.9811, -1.84072e-01, 9.44057e-02, -2.75788e-02, 5.20127e-03, -4.43099e-04),
    9: (-5.06574, -1.20413e-01, 5.02273e-02, -1.59657e-02, 2.49403e-03, -1.43545e-04),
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
