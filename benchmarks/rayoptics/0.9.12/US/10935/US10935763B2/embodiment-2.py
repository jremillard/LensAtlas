"""US10935763B2/embodiment-2: miniature camera lens, 6 elements, 4.087 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.087 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (1.988, 0.46, (1.5449, 55.93)),
    (10.868, 0.04, None),
    (5.558, 0.24, (1.8467, 23.78)),
    (3.836, 0.377, None),  # 5
    (-4.197, 0.23, (1.6713, 19.24)),
    (-12.298, 0.051, None),
    (6.204, 0.508, (1.5352, 56.09)),
    (-13.213, 0.721, None),
    (-75.909, 0.562, (1.7292, 54.68)),  # 10
    (-2.435, 0.832, None),
    (-1.581, 0.33, (1.5352, 56.09)),
    (6.752, 0.145, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18773, 1.2693e-02, 9.666e-03, -1.7119e-02, 1.7591e-02, -3.0751e-03, -2.0766e-03, 1.2429e-03),
    3: (-330.48, -2.8903e-03, -4.0983e-03, 2.407e-02, -3.7959e-03, -1.1281e-02, 1.317e-02, 4.8304e-04),
    4: (-49.639, -3.4433e-02, 2.0383e-03, 1.7004e-02, 8.0982e-03, -5.9933e-03, -7.0486e-03, 5.9386e-03),
    5: (1.0226, -5.9675e-02, -9.7853e-03, 9.9861e-03, -9.2276e-03, -8.575e-03, 6.364e-03, -6.4455e-03),
    6: (10.363, -1.9045e-02, -3.1316e-02, -2.3479e-02, 1.4615e-02, -1.3878e-02, -3.1766e-02, 2.6242e-02),
    7: (82.216, -4.2619e-02, 3.4179e-02, 1.5345e-02, -1.9685e-02, 3.8044e-03, -1.7892e-03, 2.5831e-03),
    8: (-11.574, -1.0189e-01, 5.4107e-02, -3.6651e-03, -3.1992e-03, -5.4095e-04, 1.297e-04, 1.8537e-04),
    9: (-179.46, -6.9992e-02, -1.087e-02, 1.0753e-03, 3.0857e-03, -4.7155e-04, -1.6694e-05, 2.8988e-04),
    10: (0.0, -1.3625e-02, 2.5404e-03, -3.6275e-03, 3.849e-04, -5.5357e-06, -1.1385e-06, 4.1142e-06),
    11: (-0.23676, 2.1584e-02, 4.4973e-03, -1.8748e-03, 2.794e-04, -1.4644e-06, 1.3116e-07, -1.9393e-07),
    12: (-3.0676, -4.0011e-02, 8.2527e-03, 1.2873e-04, -6.6127e-05, -7.2473e-06, 1.3625e-06, -4.4176e-08),
    13: (3.553, -2.8654e-02, 3.2705e-03, -2.7389e-04, 4.7346e-06, -4.373e-06, 8.1137e-07, -4.0376e-08),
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
