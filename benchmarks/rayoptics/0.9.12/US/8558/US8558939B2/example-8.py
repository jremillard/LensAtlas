"""US8558939B2/example-8: miniature camera lens, 3 elements, 3.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 3.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1
    (0.0, -0.23, None),  # 2: stop
    (1.06, 0.8, (1.5691, 71.3)),
    (1.809, 0.53, None),
    (-150.54, 0.3, (1.8136, 25.7)),  # 5
    (9.457, 0.43, None),
    (3.094, 0.7, (1.5831, 59.4)),
    (2.246, 0.19, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.1, None),  # 10
    (0.0, 0.5, (1.4714, 65.2)),
    (0.0, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.21132, 2.5157e-02, 5.7169e-02, -5.3583e-02, 1.7446e-01, -4.9898e-02, -6.4533e-02, 0.0),
    4: (5.3495, 4.1313e-02, -1.5012e-01, 5.8596e-01, 6.9349e-02, -3.2662e+00, 6.2554e+00, 0.0),
    5: (0.54383, -1.5035e-01, 8.7564e-02, -3.0077e-01, 6.3234e-02, -8.4388e-01, 2.2945e+00, -1.9267e+00),
    6: (-44.723, -1.1815e-01, 9.7851e-02, -6.4397e-02, -3.4183e-02, -5.6317e-04, 9.1134e-02, -5.3866e-02),
    7: (-11.656, -1.6913e-01, 4.1204e-02, 1.6015e-03, 2.3538e-03, -3.4018e-04, -5.5183e-04, 9.6269e-05),
    8: (-6.3476, -1.1136e-01, 2.3821e-02, -1.1363e-02, 2.2894e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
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
