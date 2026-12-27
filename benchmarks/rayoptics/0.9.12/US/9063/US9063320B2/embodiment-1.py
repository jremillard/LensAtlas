"""US9063320B2/embodiment-1: miniature camera lens, 6 elements, 7.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 7.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (3.329, 1.42, (1.544, 56.11)),
    (-257.684, 0.054, None),
    (0.0, 0.054, None),  # 4: stop
    (7.15, 0.6, (1.651, 21.54)),  # 5
    (3.183, 0.632, None),
    (6.753, 0.55, (1.544, 56.11)),
    (5.146, 0.144, None),
    (6.375, 0.746, (1.544, 56.11)),
    (15.638, 0.592, None),  # 10
    (-16.478, 1.6, (1.531, 55.75)),
    (-1.599, 0.127, None),
    (-8.632, 0.9, (1.544, 56.11)),
    (1.909, 0.54, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.518, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 7.8628e-04, 2.879e-05, 4.4982e-05, 1.3676e-06, 0.0, 0.0),
    3: (0.0, -3.6876e-03, 4.224e-03, -1.0098e-03, 7.2356e-05, 0.0, 0.0),
    5: (0.0, -2.1007e-02, 8.1243e-03, -1.8756e-03, 1.3736e-04, 0.0, 0.0),
    6: (0.0, -2.1613e-02, 5.4947e-03, -1.09e-03, 9.0234e-05, 0.0, 0.0),
    7: (0.0, -8.5226e-03, -5.7846e-04, 1.5515e-05, 0.0, 0.0, 0.0),
    8: (0.0, -1.0873e-02, -8.5762e-04, 4.1969e-04, -1.1431e-04, 9.4499e-06, 0.0),
    9: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    10: (0.0, -9.165e-03, -3.1691e-05, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -5.5748e-03, 2.8647e-04, -5.9798e-04, 1.2032e-04, -1.316e-05, 0.0),
    12: (-4.8627, -1.2993e-02, 2.1348e-03, -3.527e-04, 3.2928e-05, -8.3881e-07, 0.0),
    13: (-158.15, -1.5226e-02, 8.954e-04, 3.4438e-05, -3.3116e-06, 5.9035e-08, 0.0),
    14: (-8.1401, -1.0316e-02, 1.0846e-03, -1.0864e-04, 6.2976e-06, -2.1372e-07, 3.5743e-09),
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
