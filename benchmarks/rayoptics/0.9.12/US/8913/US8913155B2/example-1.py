"""US8913155B2/example-1: miniature camera lens, 5 elements, 4.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.401, 0.52, (1.53463, 56.22)),
    (-10.74, 0.13, None),
    (7.578, 0.32, (1.61417, 25.64)),
    (1.958, 0.27, None),  # 5
    (4.224, 0.44, (1.53463, 56.22)),
    (34.692, 0.8, None),
    (-2.0, 0.63, (1.53463, 56.22)),
    (-1.086, 0.29, None),
    (7.512, 0.68, (1.53463, 56.22)),  # 10
    (1.396, 0.75, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.81, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.324, 1.66076e-03, -3.90365e-03, -9.33614e-04, -1.34428e-04, 0.0, 0.0),
    3: (-65.44, 6.88876e-03, 3.1592e-02, -4.49798e-02, 2.0371e-02, 0.0, 0.0),
    4: (-47.348, -3.33173e-02, 1.40676e-01, -1.35475e-01, 4.83422e-02, 0.0, 0.0),
    5: (-8.07, 1.08057e-02, 8.76319e-02, -8.03573e-02, 2.35495e-02, 0.0, 0.0),
    6: (-44.127, 9.06254e-03, -3.08109e-02, 3.92899e-02, -1.18424e-02, 0.0, 0.0),
    7: (0.784, -2.2901e-02, 6.12065e-03, -1.35306e-02, 7.78729e-03, 0.0, 0.0),
    8: (-0.303, -4.19019e-03, -6.58463e-04, 7.05634e-03, -3.77606e-03, -1.55491e-05, 0.0),
    9: (-1.559, 1.69598e-02, -2.21033e-02, 8.26692e-03, 1.83657e-03, -7.35257e-04, 0.0),
    10: (-438.512, -2.17832e-02, 1.20323e-03, 5.91454e-04, -8.67482e-05, 3.54084e-06, -1.20847e-08),
    11: (-7.775, -3.07518e-02, 5.44554e-03, -8.17781e-04, 6.80091e-05, -2.19957e-06, 1.27436e-09),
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
