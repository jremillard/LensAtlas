"""US8018662B2/example-3: miniature camera lens, 3 elements, 2.755 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.755 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.001, 0.435, (1.5247, 56.2)),
    (5.28, 0.4001, None),
    (-1.336, 0.28, (1.6142, 26)),
    (35.726, 0.273, None),  # 5
    (0.783, 0.592, (1.5247, 56.2)),
    (1.268, 0.5, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1385921, -1.105327e-01, 4.341908e-01, -4.539008e+00, 1.358329e+01, -2.220118e+01, 0.0, 0.0),
    3: (0.0, -4.750056e-01, 2.515805e+00, -2.200691e+01, 8.149431e+01, -1.689783e+02, 1.35545e+02, 0.0),
    4: (0.0, -1.889448e+00, 9.971419e+00, -5.14465e+01, 1.72727e+02, -3.092295e+02, 2.261174e+02, 0.0),
    5: (0.0, -2.682545e+00, 1.226094e+01, -3.987432e+01, 8.895554e+01, -1.046861e+02, 5.158349e+01, 0.0),
    6: (-5.613991, -5.825126e-01, 4.770209e-01, -2.430452e-01, 1.108924e-01, -3.246531e-02, 3.111906e-02, -1.768331e-02),
    7: (-2.130209, -4.614729e-01, 2.65365e-01, -5.695514e-02, -7.639584e-02, 6.733014e-02, -2.054796e-02, 2.128754e-03),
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
