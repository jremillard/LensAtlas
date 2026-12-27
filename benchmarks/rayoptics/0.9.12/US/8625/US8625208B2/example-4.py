"""US8625208B2/example-4: miniature camera lens, 5 elements, 3.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.554, 0.7, (1.53368, 55.9)),
    (-12.927, 0.02, None),
    (8.964, 0.34, (1.6142, 25.59)),
    (1.816, 0.49, None),  # 5
    (-50.568, 0.55, (1.54455, 55.96)),
    (-5.071, 0.25, None),
    (-4.044, 0.56, (1.54455, 55.96)),
    (-1.167, 0.52, None),
    (-1.032, 0.3, (1.53368, 55.9)),  # 10
    (-10.746, 0.31, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.25, 7.95342e-03, -1.27528e-02, 3.00281e-02, 0.0, 0.0, 0.0),
    3: (-464.767, 6.2193e-02, -4.63585e-02, 7.77212e-02, 0.0, 0.0, 0.0),
    4: (-175.971, 2.16665e-02, -8.82342e-02, 9.43827e-02, -4.27755e-02, 0.0, 0.0),
    5: (1.389, -7.83921e-02, 4.1689e-02, -5.26214e-02, 2.33161e-02, 0.0, 0.0),
    6: (0.0, -2.12686e-02, -2.93123e-02, 4.07694e-02, -8.3804e-03, 0.0, 0.0),
    7: (-3.923, 1.23522e-02, -5.707e-02, -1.53639e-02, 1.8199e-02, 0.0, 0.0),
    8: (1.427, -6.01029e-02, 9.64419e-02, -1.06614e-01, 3.50262e-02, -2.29025e-03, 0.0),
    9: (-0.577, 1.85483e-02, 7.12409e-02, -1.79445e-02, 2.27696e-03, 8.09449e-05, 0.0),
    10: (-1.661, 4.64844e-02, -8.2899e-03, 8.56243e-04, 1.35252e-04, -1.62567e-05, -3.36708e-06),
    11: (-2709.502, -2.62873e-02, 2.01195e-03, -8.80401e-04, 2.69088e-05, 9.46183e-06, -1.6905e-06),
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
