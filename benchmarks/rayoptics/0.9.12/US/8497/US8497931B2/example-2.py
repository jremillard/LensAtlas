"""US8497931B2/example-2: miniature camera lens, 4 elements, 4.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.758, 0.69, (1.53368, 55.9)),
    (-7.326, 0.05, None),
    (9.4, 0.35, (1.61421, 25.6)),
    (2.029, 0.9, None),  # 5
    (-2.781, 0.45, (1.53368, 55.9)),
    (-0.977, 0.36, None),
    (-3.216, 0.38, (1.53368, 55.9)),
    (2.055, 0.82, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.1, None),
    (0.0, 0.4, (1.5255, 62.5)),
    (0.0, 0.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.201, -1.28866e-02, -3.4772e-03, -3.24761e-02, 3.19247e-02, 8.02252e-03, -3.41915e-02),
    3: (0.889, -2.11824e-02, 1.31154e-02, -2.90963e-02, 1.07345e-01, 6.71853e-03, -7.87256e-02),
    4: (-0.143, -2.91966e-02, -6.82619e-03, 6.70017e-02, 5.37757e-02, 1.08429e-01, -1.6383e-01),
    5: (-3.334, 3.59799e-02, 1.11407e-02, -6.04249e-02, 1.48819e-01, 3.4602e-02, -9.03667e-02),
    6: (-0.351, -7.45371e-02, 2.95904e-02, 1.64954e-02, -2.07768e-02, 3.10119e-03, 1.91666e-04),
    7: (-2.985, -1.20044e-01, 6.16549e-02, -8.76365e-03, 1.38155e-02, -5.04586e-04, -2.2558e-03),
    8: (-0.752, -8.58311e-04, -1.26174e-02, 8.14929e-03, -1.80902e-03, 2.8488e-04, -3.17689e-05),
    9: (-18.502, -7.38668e-02, 2.21581e-02, -7.80092e-03, 1.62771e-03, -1.87294e-04, 7.70351e-06),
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
# From surface 9, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[8:-1])
)
print(json.dumps(out))
