"""US7196855B2/example-7: miniature camera lens, 3 elements, 4.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.239, 1.1, (1.525, 56)),  # 1: stop
    (-1.997, 0.58, None),
    (-0.876, 0.7, (1.607, 27)),
    (-2.667, 0.52, None),
    (1.576, 1.3, (1.525, 56)),  # 5
    (2.566, 0.4, None),
    (0.0, 0.3, (1.51633, 64.1)),
    (0.0, 0.2, None),
    (0.0, 0.45, (1.51633, 64.1)),
    (0.0, 0.514386, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.20933, -3.82364e-02, -2.63801e-02, -6.10239e-02, 1.83338e-02, 0.0),
    2: (1.90458, -4.63123e-02, -1.9777e-02, 6.47328e-02, -4.45104e-02, 0.0),
    3: (-2.39028, -2.30131e-01, 2.17675e-01, 1.70144e-01, -3.53937e-01, 1.51751e-01),
    4: (1.7005, -6.05383e-02, 1.25158e-01, -1.4591e-02, -1.18824e-02, 3.53296e-03),
    5: (-5.22303, -3.24548e-02, 4.8332e-03, 2.0298e-04, -2.19007e-04, 1.07363e-05),
    6: (-1.26552, -5.77008e-02, 7.93873e-03, -1.12663e-03, 1.17517e-04, -9.43985e-06),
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
