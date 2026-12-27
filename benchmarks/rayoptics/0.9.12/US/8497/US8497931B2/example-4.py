"""US8497931B2/example-4: miniature camera lens, 4 elements, 3.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.643, 0.58, (1.53368, 55.9)),
    (-6.92, 0.05, None),
    (11.636, 0.35, (1.61421, 25.6)),
    (2.165, 0.83, None),  # 5
    (-2.312, 0.44, (1.53368, 55.9)),
    (-0.826, 0.14, None),
    (-4.818, 0.56, (1.53368, 55.9)),
    (1.351, 0.8, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.1, None),
    (0.0, 0.4, (1.5255, 62.5)),
    (0.0, 0.018, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.3, -1.41478e-02, -4.30498e-02, -6.2029e-02, 1.23895e-02, 1.30949e-03, 3.28896e-02),
    3: (30.668, -4.5229e-02, -6.12369e-02, -6.13748e-02, 8.19403e-02, 9.13529e-02, 4.10486e-01),
    4: (0.026, -3.2913e-02, -4.99091e-02, 5.93086e-02, 1.62547e-01, 2.5499e-01, -1.24494e-01),
    5: (-2.054, 4.80952e-02, -4.84885e-04, -3.7419e-02, 1.83169e-01, 9.61754e-02, -1.86825e-01),
    6: (0.67, -7.85923e-02, 2.23954e-02, -1.29784e-02, -2.49203e-03, 2.80051e-02, -5.81167e-02),
    7: (-3.25, -1.6221e-01, 7.82087e-02, -8.21294e-03, 7.86795e-03, -3.45497e-03, -2.30197e-03),
    8: (0.472, -8.23469e-03, -1.21244e-02, 8.70248e-03, -1.73017e-03, 2.66096e-04, -4.87987e-05),
    9: (-12.6, -7.45169e-02, 2.16041e-02, -7.44833e-03, 1.59104e-03, -2.30646e-04, 1.77307e-05),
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
