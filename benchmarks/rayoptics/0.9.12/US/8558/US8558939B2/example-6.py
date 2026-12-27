"""US8558939B2/example-6: miniature camera lens, 3 elements, 3.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 3.62 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1
    (0.0, -0.23, None),  # 2: stop
    (1.031, 0.66, (1.5802, 56.3)),
    (1.882, 0.58, None),
    (-2.097, 0.4, (1.8047, 24.3)),  # 5
    (-2.27, 0.7, None),
    (7.62, 0.54, (1.5802, 56.3)),
    (2.586, 0.18, None),
    (0.0, 0.15, (1.5139, 60.7)),
    (0.0, 0.1, None),  # 10
    (0.0, 0.5, (1.4692, 61.7)),
    (0.0, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.12989, 3.5854e-02, 8.1004e-02, -1.8889e-02, 1.9757e-01, -2.7042e-01, 4.6853e-01, 0.0),
    4: (6.9301, 3.334e-02, -6.6075e-02, 4.2942e-01, -3.6034e-01, -2.0868e+00, 5.9938e+00, 0.0),
    5: (-14.263, -3.1713e-01, 2.8982e-01, -4.618e-01, -3.7387e-01, -3.5973e-01, 5.8538e+00, -7.5098e+00),
    6: (-4.4822, -8.5434e-02, 6.9014e-02, -4.2386e-02, 8.8534e-03, 2.3549e-02, 9.0293e-02, -8.8386e-02),
    7: (-50.0, -1.5163e-01, 4.0238e-02, -2.5854e-03, 1.4934e-03, 5.404e-05, -2.8551e-04, 4.4231e-05),
    8: (-6.6972, -1.0839e-01, 2.7237e-02, -1.0388e-02, 1.9397e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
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
