"""US10627604B2/example-4: wide-angle lens, 5 elements, 2.74 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.74 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.003, 0.4, (1.5348, 55.7)),  # 1
    (2.464, 0.733, None),
    (4.13, 0.4, (1.5348, 55.7)),
    (3.705, 1.021, None),
    (-4.371, 2.562, (1.5348, 55.7)),  # 5
    (-2.636, 0.385, None),
    (0.0, 1.079, None),  # 7: stop
    (3.772, 1.824, (1.5348, 55.7)),
    (-1.884, 0.1, None),
    (-2.26, 0.412, (1.6503, 21.5)),  # 10
    (-21.015, 0.577, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 3.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-193.4, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.008206, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.9229, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.396, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.817e-03, -1.168e-03, 2.058e-04, 1.088e-05, 0.0, 0.0, 0.0),
    6: (0.519, 1.622e-02, 1.984e-03, -8.682e-04, 2.419e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.473e-02, 5.57e-03, -6.132e-03, 1.962e-03, -1.612e-04, -6.517e-05, 1.108e-05),
    9: (-6.277, -8.161e-02, 6.457e-02, -3.374e-02, 1.074e-02, -1.903e-03, 1.482e-04, -1.648e-06),
    10: (0.0, -2.667e-02, 3.996e-02, -1.035e-02, -8.131e-04, 1.492e-03, -3.762e-04, 3.227e-05),
    11: (0.0, -2.789e-02, 3.1e-02, -7.884e-03, 1.146e-03, 1.948e-05, 3.02e-05, -8.23e-06),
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
