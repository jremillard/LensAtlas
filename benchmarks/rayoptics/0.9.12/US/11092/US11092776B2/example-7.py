"""US11092776B2/example-7: miniature camera lens, 5 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (12.9882, 1.0, (1.713, 53.94)),
    (2.8235, 2.2109, None),
    (3.0637, 0.8, (1.544, 55.86)),
    (1.1988, 1.3276, None),  # 5
    (-7.3199, 0.8, (1.821, 24.06)),
    (-3.0703, 1.228, None),
    (0.0, 0.6773, None),  # 8: stop
    (2.491, 1.4501, (1.544, 55.86)),
    (-0.8062, 0.05, None),  # 10
    (-0.7355, 0.4, (1.661, 20.37)),
    (-1.4915, 0.4299, None),
    (0.0, 0.61, (1.517, 64.17)),
    (0.0, 1.3525, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.0, 6.192286e-03, -1.214209e-02, 1.418989e-03, -5.399502e-05, 0.0, 0.0, 0.0),
    5: (-1.921853, 1.285674e-01, -5.864266e-02, 5.84142e-03, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 1.876056e-02, -2.015024e-03, -3.969148e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.97939e-02, -5.589227e-03, 1.657509e-03, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.675256e-02, 1.095062e-01, -2.907705e-01, 3.885304e-01, -2.892146e-01, 8.304341e-02, 0.0),
    10: (-0.9846783, 2.033247e-01, -3.524377e-02, -9.827388e-02, 5.249235e-02, 4.562422e-02, -5.270045e-02, 1.445242e-02),
    11: (-0.9507131, 2.656168e-01, -9.713389e-02, 4.875198e-02, -3.502489e-02, 3.347101e-02, -9.378168e-03, 0.0),
    12: (-0.5349122, 9.762042e-02, -2.498066e-02, 6.027896e-02, -3.937226e-02, 1.510604e-02, -1.821184e-03, 0.0),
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
