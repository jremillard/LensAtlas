"""US9835825B2/example-4: miniature camera lens, 6 elements, 6.3 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.3 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.949, 0.909, (1.5346, 56.1)),  # 1: stop
    (-98.128, 0.055, None),
    (-229.614, 0.237, (1.6355, 23.9)),
    (4.566, 0.559, None),
    (20.772, 0.98, (1.5346, 56.1)),  # 5
    (-13.495, 0.177, None),
    (-11.944, 0.238, (1.5346, 56.1)),
    (52.527, 0.526, None),
    (4.754, 0.696, (1.6355, 23.9)),
    (4.174, 0.341, None),  # 10
    (-15.27, 0.945, (1.5346, 56.1)),
    (3.792, 0.15, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.582, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.252e-03, 1.015e-02, -1.581e-02, 6.976e-03, 3.286e-03, -3.094e-03, 5.528e-04),
    2: (0.0, 1.743e-01, -4.56e-01, 5.706e-01, -3.726e-01, 1.243e-01, -2.026e-02, 1.581e-03),
    3: (0.0, 1.881e-01, -4.965e-01, 6.069e-01, -3.275e-01, 3.112e-02, 3.293e-02, -8.402e-03),
    4: (0.0, 7.13e-02, -1.381e-01, 1.9e-01, -8.825e-02, -1.555e-02, 2.213e-02, -3.252e-03),
    5: (0.0, 4.354e-04, -2.128e-02, 4.538e-02, -5.976e-02, 4.648e-02, -2.058e-02, 3.465e-03),
    6: (0.0, -1.697e-02, -1.468e-03, -2.963e-02, 1.397e-02, -1.849e-03, -9.515e-04, 3.661e-04),
    7: (0.0, -5.057e-02, 2.576e-02, -3.928e-02, 2.619e-03, 9.02e-04, 3.078e-03, -8.405e-04),
    8: (0.0, -1.028e-01, 1.035e-01, -7.558e-02, 2.323e-02, 2.053e-03, -2.476e-03, 3.699e-04),
    9: (0.0, -1.21e-01, 4.499e-02, -2.28e-02, 3.768e-03, 2.025e-03, -1.144e-03, 1.578e-04),
    10: (0.0, -7.454e-02, 4.11e-03, 3.789e-04, -5.602e-05, 1.397e-05, 1.279e-06, -3.94e-07),
    11: (0.0, -8.124e-02, 1.551e-02, -1.272e-04, -1.421e-04, 6.317e-07, 9.076e-07, -1.017e-08),
    12: (0.0, -9.633e-02, 2.184e-02, -2.375e-03, 7.748e-05, 2.621e-06, 1.777e-08, -1.673e-08),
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
