"""US12596240B2/embodiment-1: camera lens, 8 elements, 21.999 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 21.999 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.837, 0.889, (1.5731, 37.65)),  # 1
    (-20.302, 1.869, None),
    (-11.842, 0.4, (1.6422, 22.4)),
    (8.631, 0.4, None),
    (7.439, 0.701, (1.5445, 55.96)),  # 5
    (-1016.183, 0.459, None),
    (-244.855, 1.007, (1.5445, 55.96)),
    (-4.791, 1.0, None),  # 8: stop
    (-23.864, 0.4, (1.5445, 55.96)),
    (3.953, 2.049, None),  # 10
    (7.996, 0.959, (1.6714, 19.27)),
    (20.258, 6.022, None),
    (-26.885, 0.6, (1.6714, 19.27)),
    (-127.054, 1.443, None),
    (-14.148, 1.06, (1.5731, 37.65)),  # 15
    (-18.241, 1.822, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.1639e-05, 6.0054e-05, 8.6396e-06, -2.2041e-07),
    2: (0.0, 5.8633e-04, 7.3252e-05, 7.4744e-06, -5.8661e-07),
    3: (0.0, -7.0037e-04, -1.9898e-04, -1.8774e-05, 2.9685e-07),
    4: (0.0, -1.1742e-03, -1.9647e-04, -2.4243e-05, 5.3635e-06),
    5: (0.0, -1.2977e-03, -9.0202e-05, -2.2704e-06, 9.5701e-07),
    6: (0.0, 1.037e-03, 1.7134e-05, 2.3538e-06, -1.74e-06),
    7: (0.0, -5.1023e-04, -4.747e-06, -9.8158e-06, 3.7361e-07),
    8: (0.0, -2.8113e-04, -5.1933e-05, -6.3363e-06, 3.654e-07),
    9: (0.0, 8.8416e-03, -1.497e-03, 1.9667e-04, -1.3207e-05),
    10: (0.0, 7.6657e-03, -7.8779e-04, 1.242e-04, -4.5422e-06),
    11: (0.0, -6.0882e-03, 3.6197e-04, -4.1107e-05, 2.7115e-06),
    12: (0.0, -6.6253e-03, 2.4105e-04, -3.3557e-05, 1.3859e-06),
    13: (0.0, 2.0583e-04, 2.7586e-04, -2.5465e-05, -2.7532e-07),
    14: (0.0, 1.4314e-03, 3.1864e-04, -8.5224e-06, -1.12e-06),
    15: (0.0, -4.2498e-04, 1.1331e-04, 1.8972e-05, -8.916e-07),
    16: (0.0, -1.8677e-03, 9.7671e-05, -1.752e-07, 2.0773e-07),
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
