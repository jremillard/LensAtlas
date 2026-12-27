"""US7474478B2/example-5: miniature camera lens, 4 elements, 5.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.0, 0.9, (1.5318, 56)),  # 1: stop
    (-6.861, 0.22, None),
    (38.621, 0.6, (1.583, 30)),
    (2.2, 0.48, None),
    (8.96, 1.18, (1.5318, 56)),  # 5
    (-5.317, 0.85, None),
    (2.002, 0.8, (1.583, 30)),
    (1.468, 1.0, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.53398, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.1142, -1.3617e-02, -4.1576e-04, -2.4738e-03, 0.0, 0.0),
    2: (-18.021, 2.5791e-03, 4.2206e-03, 0.0, 0.0, 0.0),
    3: (-30.0, -3.3586e-02, 2.3989e-02, -2.9572e-03, 0.0, 0.0),
    4: (-5.0496, 2.4338e-03, 4.5761e-03, 1.5776e-04, 0.0, 0.0),
    5: (10.684, 1.0906e-02, -1.8658e-03, -1.9652e-04, 0.0, 0.0),
    6: (-2.302, -1.6615e-02, 1.2038e-02, -1.495e-03, -9.9888e-05, 1.4589e-05),
    7: (-4.8161, -4.8878e-02, 6.5756e-03, -1.3355e-04, -4.8104e-05, 2.6638e-06),
    8: (-4.0439, -3.3055e-02, 4.3797e-03, -3.9133e-04, 2.0824e-05, -6.2316e-07),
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
