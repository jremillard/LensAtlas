"""US8004777B2/example-15: miniature camera lens, 4 elements, 3.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.346, 0.577, (1.5305, 55.7)),
    (33.174, 0.05, None),
    (4.831, 0.35, (1.632, 23.4)),
    (1.87, 0.454, None),  # 5
    (-4.83, 0.552, (1.5305, 55.7)),
    (-1.781, 0.431, None),
    (2.231, 0.448, (1.5305, 55.7)),
    (1.024, 0.6, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.28483, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.140576, 3.11424e-03, 2.59219e-02, -1.15754e-02, 3.96794e-02, 0.0),
    3: (-29.882, 3.38572e-02, 1.58745e-01, -8.27025e-03, 6.42671e-02, 0.0),
    4: (-7.82217, -6.03188e-03, 1.72522e-01, 6.78036e-02, -9.14885e-02, 0.0),
    5: (-0.570687, 3.19669e-02, 3.49013e-02, 1.08012e-01, 4.85856e-02, 0.0),
    6: (19.7888, 9.68469e-02, -1.3518e-01, 1.37422e-01, -6.35003e-02, 0.0),
    7: (-3.06571, 3.35323e-02, -2.61538e-02, 3.71421e-02, 1.9409e-02, -1.93848e-02),
    8: (-30.0, -2.57584e-01, 1.34386e-01, -3.01661e-02, 3.92204e-03, -3.38526e-04),
    9: (-7.12076, -1.43701e-01, 4.92795e-02, -1.24559e-02, 1.63256e-03, -7.23404e-05),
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
