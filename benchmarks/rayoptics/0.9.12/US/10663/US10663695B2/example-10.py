"""US10663695B2/example-10: miniature camera lens, 6 elements, 3.44 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.44 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3307, None),  # 1: stop
    (1.1656, 0.5915, (1.535, 55.66)),
    (3.2584, 0.02, None),
    (4.2192, 0.22, (1.65, 21.54)),
    (2.8917, 0.3502, None),  # 5
    (64.3687, 0.3323, (1.535, 55.66)),
    (-28.0162, 0.304, None),
    (-1.9365, 0.3653, (1.535, 55.66)),
    (-0.8541, 0.02, None),
    (-3.6746, 0.3331, (1.65, 21.54)),  # 10
    (-5.2942, 0.0884, None),
    (-9.0064, 0.3454, (1.535, 55.66)),
    (1.3243, 0.1508, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6084, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.022505e-02, 2.356933e-02, 7.281789e-02, -5.384696e-01, 9.67558e-01, -7.247154e-01, 0.0),
    3: (0.0, -6.870573e-01, 1.318411e+00, -9.087701e-02, -3.800909e+00, 5.361136e+00, -2.420149e+00, 0.0),
    4: (0.0, -6.21736e-01, 1.527953e+00, -4.406743e-01, -3.538117e+00, 5.811253e+00, -2.7225e+00, 0.0),
    5: (0.0, -3.810617e-02, 7.970939e-01, -1.79688e+00, 4.732877e+00, -7.977381e+00, 7.291796e+00, 0.0),
    6: (0.0, -2.275473e-01, 3.697978e-01, -3.341046e+00, 1.086985e+01, -1.758402e+01, 1.138492e+01, 0.0),
    7: (0.0, -1.438132e-01, 9.149466e-03, -1.003509e+00, 2.470956e+00, -3.197994e+00, 2.003472e+00, -2.874541e-01),
    8: (0.0, 3.092851e-02, 6.03846e-02, -2.825179e-01, 1.40084e-01, 1.082234e-01, -8.986417e-02, 1.744251e-02),
    9: (-3.0, 7.469268e-02, -3.792828e-01, 8.990079e-01, -8.283808e-01, 3.38628e-01, -4.906978e-02, -1.458128e-03),
    10: (0.0, 1.631644e-01, -5.773575e-01, 1.027874e+00, -1.018327e+00, 5.132409e-01, -1.195106e-01, 9.53928e-03),
    11: (0.0, -1.689672e-02, -1.522919e-01, 3.456524e-01, -3.338282e-01, 1.569316e-01, -3.54782e-02, 3.10387e-03),
    12: (0.0, -3.053348e-01, 2.629008e-01, -1.1542e-01, 3.276455e-02, -6.087204e-03, 6.702436e-04, -3.273933e-05),
    13: (-11.0, -1.838253e-01, 1.539175e-01, -1.006508e-01, 4.158624e-02, -1.012698e-02, 1.308355e-03, -6.843487e-05),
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
