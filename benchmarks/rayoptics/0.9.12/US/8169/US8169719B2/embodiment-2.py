"""US8169719B2/embodiment-2: miniature camera lens, 3 elements, 5.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 5.2 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.931, 1.12, (1.583, 59.5)),  # 1
    (5.389, 0.3, None),
    (0.0, 0.75, None),  # 3: stop
    (-1.375, 0.75, (1.821, 24.1)),
    (-1.88, 0.22, None),  # 5
    (4.17, 1.57, (1.53, 55.8)),
    (6.37, 1.23, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.6858, 1.391e-02, 8.98e-05, 2.696e-03, -7.952e-04, 0.0, 0.0, 0.0, 0.0),
    2: (18.4882, -1.557e-02, -1.068e-02, 7.844e-04, -4.827e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.6311, -3.887e-02, -6.302e-03, 5.866e-02, -2.294e-01, 2.953e-01, -1.378e-01, -3.743e-03, -1.281e-05),
    5: (0.4237, -2.418e-02, 3.98e-02, -1.249e-02, 4.833e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-48.0081, -1.175e-02, 4.749e-03, -5.716e-04, 2.676e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-32.1804, -1.473e-02, 5.95e-05, 9.708e-05, -1.029e-06, 0.0, 0.0, 0.0, 0.0),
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
