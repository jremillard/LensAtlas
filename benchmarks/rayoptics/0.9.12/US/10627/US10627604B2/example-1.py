"""US10627604B2/example-1: wide-angle lens, 5 elements, 2.43 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.43 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.06, 0.4, (1.5348, 55.7)),  # 1
    (2.917, 1.749, None),
    (3.934, 0.4, (1.5348, 55.7)),
    (3.23, 1.588, None),
    (-3.869, 3.046, (1.5348, 55.7)),  # 5
    (-2.79, 0.657, None),
    (0.0, 1.286, None),  # 7: stop
    (4.109, 1.865, (1.5348, 55.7)),
    (-1.842, 0.099, None),
    (-2.181, 0.361, (1.6503, 21.5)),  # 10
    (-16.332, 0.577, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 3.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.06077, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.3416, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.8349, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.7373, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -6.169e-04, -2.988e-04, 1.362e-04, -8.131e-06, 0.0, 0.0, 0.0),
    6: (0.3644, 1.125e-02, 2.431e-03, -7.189e-04, 1.287e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.125e-02, 7.094e-03, -6.34e-03, 1.909e-03, -1.614e-04, -6.317e-05, 1.131e-05),
    9: (-6.152, -8.394e-02, 6.45e-02, -3.376e-02, 1.074e-02, -1.9e-03, 1.481e-04, -1.685e-06),
    10: (0.0, -2.815e-02, 4.025e-02, -1.022e-02, -8.004e-04, 1.492e-03, -3.757e-04, 3.218e-05),
    11: (0.0, -3.249e-02, 3.221e-02, -8.012e-03, 9.924e-04, 1.974e-05, 4.342e-05, -1.2e-05),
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
