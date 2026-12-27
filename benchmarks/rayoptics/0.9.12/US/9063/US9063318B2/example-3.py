"""US9063318B2/example-3: miniature camera lens, 7 elements, 4.35 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.35 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.811, 0.435, (1.5346, 56.16)),  # 1
    (2.061, 0.379, None),
    (0.0, -0.31, None),  # 3: stop
    (2.972, 0.757, (1.5346, 56.16)),
    (-4.842, 0.026, None),  # 5
    (2.739, 0.28, (1.6355, 23.911)),
    (1.327, 0.21, None),
    (10.737, 0.392, (1.5346, 56.16)),
    (-6.667, 0.443, None),
    (-2.288, 0.483, (1.6355, 23.911)),  # 10
    (-2.741, 0.025, None),
    (2.522, 0.509, (1.5438, 55.57)),
    (6.671, 0.495, None),
    (-4.708, 0.3, (1.5438, 55.57)),
    (4.458, 0.06, None),  # 15
    (0.0, 0.3, (1.5168, 64.198)),
    (0.0, 0.611, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.541e-02, -1.294e-02, 2.519e-03, -8.191e-03, 3.676e-03, -5.541e-04, -1.56e-05),
    2: (0.0, -3.036e-02, -1.835e-02, -1.075e-03, 1.662e-04, 1.087e-04, 1.381e-05, -4.163e-05),
    4: (0.0, 1.723e-02, -7.877e-04, 6.396e-03, -1.598e-04, -1.465e-04, 5.068e-05, 1.269e-06),
    5: (0.0, 8.057e-02, -3.527e-02, 4.455e-03, 5.365e-03, -2.077e-03, 3.349e-04, 9.495e-11),
    6: (-20.79, -7.974e-02, 8.318e-04, 6.39e-03, 3.628e-04, 2.432e-04, -1.814e-10, -8.206e-11),
    7: (-5.518, -3.273e-03, -3.079e-02, 1.859e-02, 3.98e-03, -8.549e-03, 4.813e-03, 5.236e-12),
    8: (0.0, 1.333e-01, -2.718e-02, -2.275e-02, 4.214e-03, 7.364e-03, -3.03e-03, 0.0),
    9: (0.0, 1.166e-01, 8.934e-03, -2.356e-02, 6.432e-03, 8.451e-05, -3.635e-04, 0.0),
    10: (0.0, 1.782e-01, -1.101e-01, 3.986e-02, -4.996e-03, -1.086e-03, -7.581e-11, 6.501e-12),
    11: (-2.43, 2.99e-02, -2.219e-02, 1.953e-03, 3.378e-03, -6.961e-04, -2.481e-05, -4.169e-05),
    12: (-10.42, -1.359e-02, -3.048e-02, 4.457e-03, -2.316e-05, -8.171e-05, -2.648e-05, -1.689e-06),
    13: (0.0, 2.248e-02, -4.633e-02, 1.394e-02, -2.365e-03, 1.547e-04, -6.468e-07, 1.539e-07),
    14: (2.886, -4.729e-02, 1.124e-02, 6.397e-04, -8.194e-05, -2.782e-05, -4.383e-08, 3.462e-07),
    15: (-29.41, -4.789e-02, 7.971e-03, -6.186e-04, 4.033e-05, -3.314e-07, -1.067e-06, 6.428e-08),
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
