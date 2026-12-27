"""US8411374B2/example-7: miniature camera lens, 5 elements, 4.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (2.386, 0.7, (1.53463, 56.22)),
    (-571.375, 0.22, None),
    (10.074, 0.33, (1.61417, 25.64)),
    (2.336, 0.34, None),  # 5
    (6.064, 0.93, (1.53463, 56.22)),
    (-23.008, 0.64, None),
    (-10.077, 0.88, (1.53463, 56.22)),
    (-1.086, 0.3, None),
    (-2.785, 0.6, (1.53463, 56.22)),  # 10
    (1.678, 0.64, None),
    (0.0, 0.31, (1.51633, 64.14)),
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.249, 1.1016e-02, 8.20823e-04, 5.50513e-03, -1.85121e-03, 0.0, 0.0),
    3: (-26514025.924, 2.12839e-02, -5.23285e-03, 8.55987e-03, -8.70789e-03, 0.0, 0.0),
    4: (-164.761, -1.94228e-02, 6.68562e-03, -1.18031e-02, -5.29881e-03, 0.0, 0.0),
    5: (-0.208, -5.669e-02, 4.75946e-02, -3.27933e-02, 7.52633e-03, 0.0, 0.0),
    6: (-56.276, 6.94093e-03, -8.36869e-03, 6.12755e-03, -1.68376e-03, 0.0, 0.0),
    7: (-25.303, -1.9366e-02, -5.68041e-04, -3.64395e-03, 6.97591e-04, 0.0, 0.0),
    8: (-2.998, -3.76355e-02, 2.25529e-02, -6.08409e-03, 4.60417e-04, -2.80926e-06, 0.0),
    9: (-2.886, -1.7157e-02, -2.18361e-03, 7.3668e-03, -1.68801e-03, 1.07135e-04, 0.0),
    10: (-18.428, -9.35235e-03, -1.21051e-03, 4.45736e-04, 2.08995e-06, -2.43601e-06, -1.25165e-07),
    11: (-8.658, -1.81209e-02, 2.40699e-03, -2.77762e-04, 1.50833e-05, -6.96316e-07, 3.06251e-08),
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
