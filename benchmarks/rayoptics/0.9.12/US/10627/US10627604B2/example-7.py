"""US10627604B2/example-7: wide-angle lens, 5 elements, 2.73 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.73 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-266.505, 0.4, (1.5348, 55.7)),  # 1
    (3.656, 1.228, None),
    (7.667, 0.4, (1.5348, 55.7)),
    (5.11, 6.2, None),
    (5.321, 1.1, (1.5348, 55.7)),  # 5
    (-1.95, -0.355, None),  # 6: stop
    (0.0, 0.587, None),
    (-4.695, 1.725, (1.5348, 55.7)),
    (-2.162, 0.1, None),
    (-2.161, 0.297, (1.6503, 21.5)),  # 10
    (76.027, 0.577, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 3.448, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1518, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.665, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.165, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.396e-02, 1.021e-03, -6.709e-04, -1.225e-04, 0.0, 0.0, 0.0),
    6: (-6.171, 2.032e-02, -1.235e-02, 1.809e-03, -1.639e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.449e-01, -7.772e-02, 3.051e-02, -6.145e-03, -6.294e-04, 5.731e-04, -8.187e-05),
    9: (-9.359, -2.249e-02, -1.723e-02, 8.103e-03, 4.484e-03, -4.543e-03, 1.317e-03, -1.345e-04),
    10: (0.0, 8.884e-02, -7.456e-02, 3.918e-02, -3.89e-03, -3.951e-03, 1.404e-03, -1.348e-04),
    11: (0.0, 2.771e-02, 9.635e-03, -1.942e-02, 1.547e-02, -5.114e-03, 4.335e-04, 5.474e-05),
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
