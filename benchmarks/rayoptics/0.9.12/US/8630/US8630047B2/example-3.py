"""US8630047B2/example-3: miniature camera lens, 3 elements, 2.77 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.77 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.037, 0.442, (1.5251, 56)),
    (3.286, 0.476, None),
    (-3.453, 0.289, (1.6142, 26)),
    (15.602, 0.292, None),  # 5
    (1.254, 0.715, (1.5251, 56)),
    (1.814, 0.1, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.674, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.303e-02, -2.305e-01, 7.87e-01, -1.13e+00, 0.0, 0.0, 0.0),
    3: (0.0, 3.875e-03, -3.473e-01, 1.11e+00, -2.743e+00, 2.235e+00, -2.792e+00, 0.0),
    4: (0.0, -7.244e-01, -2.783e-01, 1.432e+01, -7.697e+01, 1.702e+02, -1.336e+02, -1.781e+01),
    5: (0.0, -1.237e+00, 2.916e+00, -3.664e+00, -9.759e-01, 9.582e+00, -7.084e+00, 2.008e-01),
    6: (-10.68, -3.921e-01, 1.058e-01, -6.539e-02, 1.254e-04, 2.452e-03, 9.836e-03, 1.846e-02),
    7: (0.0, -3.132e-01, 6.928e-02, 1.309e-02, -3.238e-02, -4.128e-04, 1.087e-02, -3.547e-03),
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
