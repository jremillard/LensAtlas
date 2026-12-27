"""US7218461B2/example-6: miniature camera lens, 3 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.014, 1.11, (1.48749, 70.2)),  # 1
    (3.211, 0.11, None),
    (0.0, 0.48, None),  # 3: stop
    (-0.857, 1.07, (1.5318, 56)),
    (-1.092, 0.1, None),  # 5
    (-4.435, 0.9, (1.583, 30)),
    (-299.633, 0.2, None),
    (0.0, 0.09, (1.7415, 14.7)),
    (0.0, 0.393225, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.40673, 1.0782e-02, 6.9227e-02, -8.0851e-02, 8.6626e-02, -3.069e-02, 0.0),
    2: (11.894, -7.3471e-02, -2.1443e-01, 3.8298e-01, -2.9968e-01, 0.0, 0.0),
    4: (1.3653, -2.2484e-01, 1.8771e-01, 1.3439e+00, -1.0263e+01, 0.0, 0.0),
    5: (-1.4125, -3.296e-02, -1.9594e-02, -1.208e-01, 1.5082e-01, -7.3808e-02, 0.0),
    6: (-0.12344, 7.4959e-02, -1.9918e-02, 2.6627e-03, -1.0508e-04, 4.0886e-05, -8.0856e-06),
    7: (50.0, -4.2708e-02, 2.2892e-02, -6.4265e-03, 4.4921e-04, 1.1159e-04, -1.4562e-05),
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
