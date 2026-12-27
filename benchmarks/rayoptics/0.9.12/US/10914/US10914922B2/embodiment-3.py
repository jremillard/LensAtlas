"""US10914922B2/embodiment-3: miniature camera lens, 6 elements, 3.985 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.985 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.313, 0.351, (1.603, 65.44)),
    (5.982, 0.067, None),
    (2.621, 0.23, (1.6713, 19.24)),
    (2.331, 0.397, None),  # 5
    (-13.901, 0.23, (1.6713, 19.24)),
    (9.762, 0.05, None),
    (6.564, 0.627, (1.5352, 56.09)),
    (-6.067, 0.691, None),
    (-48.341, 0.472, (1.7725, 49.46)),  # 10
    (-2.686, 0.938, None),
    (-1.74, 0.3, (1.5352, 56.09)),
    (6.747, 0.141, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.97452, 2.3318e-02, -1.429e-03, 1.6374e-02, 2.7015e-03, -1.3621e-02, 1.2994e-02, 0.0),
    3: (-116.65, 3.0116e-02, -1.9361e-02, 3.072e-02, 2.7946e-02, -2.1095e-02, -4.4242e-02, 4.2303e-02),
    4: (0.38425, -9.2872e-02, 3.7945e-02, 1.4076e-02, -1.7542e-02, -9.5516e-03, 3.9013e-03, 2.7841e-04),
    5: (0.0, -6.3848e-02, -6.2525e-03, 9.7485e-03, -4.4156e-03, -1.4476e-02, 1.2275e-03, -1.7368e-03),
    6: (0.0, -7.3843e-02, -2.7335e-02, 4.3728e-03, -1.1248e-02, -1.0853e-02, -8.7134e-04, 7.5651e-03),
    7: (51.843, -9.3044e-02, 2.5027e-02, 2.9944e-03, -1.237e-02, 7.451e-03, -7.5411e-04, 0.0),
    8: (-11.361, -7.7101e-02, 3.6063e-02, -4.1258e-03, -4.9699e-04, 7.9881e-04, -2.5203e-04, 8.8127e-05),
    9: (-40.561, -7.2113e-02, -3.3051e-03, -3.3928e-03, 4.1395e-03, -1.4185e-03, 8.4624e-05, 3.0573e-04),
    10: (-182.83, -5.3201e-03, 2.5876e-03, -2.8788e-03, 2.751e-04, 2.3069e-05, 1.0596e-05, -3.5456e-06),
    11: (-0.49095, 2.497e-02, 6.0012e-03, -2.1193e-03, 2.2903e-04, -6.2921e-06, -6.4649e-07, 2.5101e-08),
    12: (-3.3116, -3.1253e-02, 6.7948e-03, 1.0768e-04, -7.0249e-05, -5.5343e-06, 1.4194e-06, -6.0423e-08),
    13: (3.3847, -2.8982e-02, 3.3272e-03, -2.5363e-04, 6.3412e-06, -4.4569e-06, 7.695e-07, -3.9748e-08),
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
