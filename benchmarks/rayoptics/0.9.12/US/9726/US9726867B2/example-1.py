"""US9726867B2/example-1: wide-angle lens, 10 elements, 4.16 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 4.16 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.8638, 1.2, (1.58313, 59.38)),  # 1
    (12.7415, 5.92, None),
    (110.0711, 1.1, (1.62041, 60.29)),
    (11.7529, 8.9, None),
    (-45.1104, 3.21, (1.59522, 67.74)),  # 5
    (15.084, 3.9, (1.7495, 35.28)),
    (-38.8036, 0.26, None),
    (-28.0067, 0.8, (1.717, 47.92)),
    (-258.557, 14.89, None),
    (0.0, 8.28, None),  # 10: stop
    (13.2964, 3.21, (1.4971, 81.56)),
    (-65.5128, 0.51, None),
    (0.0, 0.71, (1.48749, 70.23)),
    (9.553, 5.35, (1.497, 81.54)),
    (-15.4133, 0.1, None),  # 15
    (30.3341, 1.97, (1.801, 34.97)),
    (7.576, 4.31, (1.497, 81.54)),
    (-49.2267, 7.5, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 4.5418, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.4271945, -6.7044059e-05, -4.9133089e-05, 9.3050441e-06, -1.160489e-06, 1.3435898e-07, -2.1016328e-08, 6.8453571e-11),
    12: (-8.3171805, 1.6689319e-04, -5.9818843e-05, 7.8579544e-06, 4.7505228e-07, -1.2472304e-07, -1.9681347e-08, 1.8261761e-09),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
