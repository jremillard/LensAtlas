"""US9285568B2/example-6: miniature camera lens, 6 elements, 3.707 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.707 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.61, 0.342, (1.5346, 56.27)),  # 1: stop
    (5.031, 0.12, None),
    (10.993, 0.36, (1.5346, 56.27)),
    (-12.516, 0.134, None),
    (-169.966, 0.355, (1.6349, 23.89)),  # 5
    (3.772, 0.4, None),
    (12.093, 0.4, (1.6349, 23.89)),
    (6.045, 0.22, None),
    (3.363, 0.533, (1.5346, 56.27)),
    (-2.1, 0.488, None),  # 10
    (-3.288, 0.41, (1.5346, 56.27)),
    (2.121, 0.21, None),
    (0.0, 0.1, (1.5168, 64.19)),
    (0.0, 0.487, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.316839, 0.0, -1.87195e-02, 0.0, 1.66215e-02, 0.0, -9.00208e-02, 0.0, 1.14102e-01, 0.0, -7.75791e-02),
    4: (0.0, 0.0, -7.39562e-02, 0.0, -2.44559e-03, 0.0, -6.95832e-02, 0.0, 7.59247e-02, 0.0, -4.465e-02),
    5: (13.014, 2.0132e-02, -1.70256e-01, -1.22442e-01, 7.69139e-01, -1.49805e+00, 1.35601e+00, -5.21483e-01, 5.96035e-02, 0.0, 0.0),
    6: (0.0, -1.05266e-02, -2.10485e-02, -3.95751e-02, 1.55226e-02, 9.30648e-02, 4.53559e-02, -2.2231e-01, 1.41687e-01, 0.0, 0.0),
    7: (23.746, -8.9307e-03, -7.19393e-02, -6.98861e-02, 1.28727e-01, 9.55778e-02, -3.00233e-01, 2.34204e-01, -6.9244e-02, 0.0, 0.0),
    8: (0.0, -2.233e-02, -1.95224e-01, 1.13223e-01, -4.5551e-02, -1.04701e-02, 3.68069e-02, 1.25149e-02, -1.52068e-02, 0.0, 0.0),
    9: (0.0, -4.635e-02, -5.47484e-02, 6.76946e-02, -6.80409e-02, -1.52268e-03, 1.29869e-02, 1.20921e-02, -4.50573e-03, -3.32128e-03, 1.10161e-03),
    10: (0.0, -3.37077e-02, 1.43402e-01, 1.06457e-02, -2.80281e-02, -3.20247e-03, 1.47781e-03, 1.27412e-03, 3.55114e-04, -1.7031e-04, -5.93866e-05),
    11: (-0.689277, -1.1174e-01, 2.43653e-02, 3.28991e-02, 7.2383e-03, -3.80416e-03, -1.84683e-03, -1.73216e-04, 2.34755e-04, 0.0, 0.0),
    12: (-72.6036, 2.59711e-01, -4.27961e-01, 2.67626e-01, -6.35521e-02, -4.77459e-03, 3.18819e-03, 2.64097e-04, -1.19845e-04, 0.0, 0.0),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
