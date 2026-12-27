"""US7602560B2/example-8: miniature camera lens, 3 elements, 2.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.86, 0.63, (1.58913, 61.2)),  # 1: stop
    (1.54, 0.3, None),
    (-7.13, 0.51, (1.80518, 25.4)),
    (3.839, 0.2, None),
    (1.623, 0.82, (1.58913, 61.2)),  # 5
    (2.862, 0.3, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.183759, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5832, 3.1248e-01, 4.8248e-01, -1.334e+00, 3.0624e+00, -2.2581e-01, 0.0),
    2: (6.7597, 1.4816e-02, -7.8421e-01, 8.0555e+00, -3.935e+01, 7.2728e+01, 0.0),
    3: (30.0, -3.0893e-01, -7.3004e-01, 4.8842e+00, -1.4599e+01, 3.63e+00, 0.0),
    4: (8.2848, -5.9164e-01, 1.0109e+00, -1.0457e+00, 5.5447e-01, -1.4001e-01, 0.0),
    5: (-8.7543, -3.9437e-01, 2.6391e-01, -5.4467e-03, -5.3116e-02, 1.4349e-02, -6.3186e-04),
    6: (-14.342, -1.2573e-01, -2.03e-02, 2.9277e-02, -1.1223e-02, 1.5708e-03, -4.0279e-05),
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
