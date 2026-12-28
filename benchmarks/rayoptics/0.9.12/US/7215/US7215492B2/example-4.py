"""US7215492B2/example-4: miniature camera lens, 4 elements, 4.75 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.75 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (3.4, 0.95, (1.58913, 61.2)),
    (-53.442, 0.49, None),
    (10.504, 0.6, (1.583, 30)),
    (2.607, 0.36, None),  # 5
    (15.046, 1.41, (1.5318, 56)),
    (-1.556, 0.36, None),
    (5.353, 0.75, (1.583, 30)),
    (1.348, 0.6, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 10
    (0.0, 0.663734, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (5.4358, -2.2598e-02, 7.0512e-03, -1.2423e-02, 0.0, 0.0),
    3: (-50.0, -4.2476e-03, 1.0331e-02, 0.0, 0.0, 0.0),
    4: (33.549, -5.9963e-02, 2.2155e-02, -1.3759e-03, 0.0, 0.0),
    5: (-10.525, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (50.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-4.343, -4.7424e-02, 1.5084e-02, -3.0154e-03, 4.1085e-04, 4.7479e-05),
    8: (-0.65973, -8.4731e-02, 1.4086e-02, -1.2273e-03, 7.2494e-05, -2.0434e-05),
    9: (-4.9281, -4.6516e-02, 8.3946e-03, -1.0675e-03, 6.7472e-05, -2.4651e-06),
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
