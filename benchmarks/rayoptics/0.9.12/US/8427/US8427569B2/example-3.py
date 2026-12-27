"""US8427569B2/example-3: miniature camera lens, 5 elements, 4.81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.81 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.792, 0.78, (1.5447, 56.2)),  # 1
    (57.549, 0.05, None),
    (0.0, 0.05, None),  # 3: stop
    (15.461, 0.3, (1.632, 23.4)),
    (2.544, 0.41, None),  # 5
    (6.186, 0.36, (1.632, 23.4)),
    (8.531, 0.64, None),
    (-9.117, 1.06, (1.5447, 56.2)),
    (-1.182, 0.4, None),
    (-2.455, 0.45, (1.5447, 56.2)),  # 10
    (2.057, 0.56, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.496782, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.2828, 1.8157e-03, 3.6321e-03, 2.5085e-03, 3.6227e-04, 1.534e-03, 1.5062e-04),
    2: (50.0, 3.8939e-02, 1.1307e-02, 1.7605e-03, -6.2245e-03, -2.1671e-02, 1.7162e-02),
    4: (-50.0, -8.7875e-03, 6.4359e-02, -9.1504e-02, 2.9139e-02, -2.4095e-03, 9.774e-05),
    5: (-6.6081, 1.3885e-02, 6.9097e-02, -8.5538e-02, 4.6544e-02, -7.7168e-03, 2.6204e-04),
    6: (-7.6395, -6.3122e-02, 1.8164e-03, 9.0117e-03, -6.7614e-04, 5.0409e-03, -3.8787e-03),
    7: (-19.178, -4.3032e-02, -1.0803e-03, -1.8993e-03, 5.2273e-03, 1.4113e-03, -1.0676e-03),
    8: (-1.542, -1.3389e-02, 1.0698e-02, -4.8204e-03, -2.9713e-04, 5.4057e-04, -7.2497e-05),
    9: (-3.602, -3.8865e-02, 1.9925e-02, -1.8305e-03, -4.0295e-05, -9.1416e-05, 1.5057e-05),
    10: (-14.109, -2.9404e-02, 9.6542e-03, -4.2471e-04, -1.6082e-04, 2.3786e-05, -1.0116e-06),
    11: (-13.938, -2.4657e-02, 4.7086e-03, -7.9679e-04, 7.9104e-05, -3.2046e-06, 1.5825e-08),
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
