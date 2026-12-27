"""US9835825B2/example-5: miniature camera lens, 6 elements, 5.64 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.64 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.92, 0.775, (1.5346, 56.1)),  # 1: stop
    (18.951, 0.042, None),
    (-278.506, 0.238, (1.6355, 23.9)),
    (3.481, 0.237, None),
    (2.706, 0.455, (1.5346, 56.1)),  # 5
    (6.053, 0.386, None),
    (-2.832, 0.523, (1.5346, 56.1)),
    (-3.718, 0.28, None),
    (4.395, 1.004, (1.6355, 23.9)),
    (3.026, 0.123, None),  # 10
    (4.096, 0.74, (1.5346, 56.1)),
    (4.658, 0.15, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 1.351, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.343e-03, 1.228e-02, -2.152e-02, 6.706e-03, 3.56e-03, -3.355e-03, 2.569e-05),
    2: (0.0, 1.757e-01, -4.966e-01, 5.78e-01, -3.658e-01, 1.014e-01, 1.928e-03, -5.101e-03),
    3: (0.0, 1.698e-01, -4.83e-01, 6.095e-01, -3.535e-01, 5.194e-02, 3.49e-02, -1.188e-02),
    4: (0.0, -4.912e-04, -9.2e-02, 1.704e-01, -8.597e-02, -8.383e-03, 2.072e-02, -4.536e-03),
    5: (0.0, -4.045e-02, -6.692e-02, 6.874e-02, -7.72e-02, 4.907e-02, -1.518e-02, 3.25e-03),
    6: (0.0, 8.533e-04, -1.424e-02, -2.975e-02, 1.607e-02, -8.649e-04, -1.295e-05, 9.492e-04),
    7: (0.0, -2.304e-02, 4.427e-02, -2.227e-02, 9.644e-04, 1.563e-03, 2.818e-03, -1.326e-03),
    8: (0.0, -1.398e-01, 1.161e-01, -6.171e-02, 2.276e-02, 2.432e-05, -2.446e-03, 3.55e-04),
    9: (0.0, -1.479e-01, 6.628e-02, -3.565e-02, 1.008e-02, 7.377e-04, -1.492e-03, 2.857e-04),
    10: (0.0, -6.9e-02, 4.109e-03, 1.831e-04, -1.378e-04, 2.007e-05, 4.261e-07, -1.668e-07),
    11: (0.0, -8.716e-02, 1.354e-02, -9.241e-05, -1.107e-04, 4.442e-07, 8.477e-07, -3.171e-08),
    12: (0.0, -7.134e-02, 1.513e-02, -1.382e-03, 1.076e-05, 4.874e-06, -4.061e-09, -1.634e-08),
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
