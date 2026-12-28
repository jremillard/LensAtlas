"""US10488635B2/example-3: wide-angle lens, 4 elements, 0.63 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -1.426
STOP = 5
EPD = 0.63 / 2.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.9, 0.3, (1.883, 40.76)),  # 1
    (1.805, 1.33, None),
    (2.059, 2.06, (1.61441, 25.11)),
    (15.195, 0.51, None),
    (0.0, 0.1, None),  # 5: stop
    (0.894, 0.3, (1.68948, 31.02)),
    (0.65, 0.8, (1.59201, 67.02)),
    (-0.675, 0.05, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.23, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.56977e-02, -2.42074e-02, -1.25273e-03),
    4: (0.0, -1.6089e-01, 6.00386e-02, 0.0),
    6: (0.0, -1.76167e-01, 7.56171e-02, 0.0),
    8: (0.0, 2.0145e+00, -7.30124e+00, 1.5149e+01),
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
sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
