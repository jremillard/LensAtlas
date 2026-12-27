"""US9448387B2/example-1: miniature camera lens, 6 elements, 4.33 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.33 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.952, 0.545, (1.5346, 56.1)),  # 1
    (-5.004, 0.135, None),  # 2: stop
    (-6.123, 0.687, (1.5346, 56.1)),
    (-2.024, 0.039, None),
    (-6.319, 0.276, (1.6355, 24)),  # 5
    (4.221, 0.574, None),
    (-2.502, 0.6, (1.6142, 26)),
    (-1.965, 0.089, None),
    (2.907, 0.651, (1.5346, 56.1)),
    (2.542, 0.468, None),  # 10
    (-14.797, 0.385, (1.5346, 56.1)),
    (3.222, 0.1, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.594, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.137e-02, -2.984e-03, -4.195e-02, 2.21e-02, 1.049e-02, -2.184e-02, 9.763e-03),
    2: (0.0, -2.31e-02, 2.771e-03, -2.867e-02, 1.898e-02, 2.73e-02, -5.132e-02, 2.649e-02),
    3: (0.0, 4.012e-02, -2.211e-02, 2.33e-02, -5.307e-02, 2.119e-02, -5.489e-03, 3.489e-03),
    4: (0.0, -1.972e-02, -2.138e-02, 2.704e-03, 4.225e-04, -1.088e-03, 7.878e-04, -8.316e-04),
    5: (0.0, -1.503e-01, 4.707e-02, 2.472e-02, -1.528e-04, 1.313e-02, -1.462e-02, 3.514e-03),
    6: (0.0, -8.746e-02, 4.078e-02, 9.095e-04, 2.146e-03, -6.727e-03, 6.47e-03, -1.933e-03),
    7: (0.0, 1.303e-01, -1.218e-01, 8.443e-02, -5.973e-02, 9.218e-03, 5.782e-03, -1.73e-03),
    8: (0.0, 3.252e-02, 1.663e-02, -1.486e-02, 1.026e-03, -1.109e-03, 2.84e-04, 2.827e-04),
    9: (0.0, -1.577e-01, 5.096e-02, -1.989e-02, 2.009e-03, -4.004e-04, 1.63e-04, -4.771e-06),
    10: (0.0, -1.226e-01, 2.829e-02, -8.356e-03, 9.028e-04, 2.097e-04, -5.171e-05, 2.624e-06),
    11: (0.0, -8.75e-02, 1.549e-02, 2.275e-04, 2.362e-05, -5.834e-05, 6.461e-06, -1.641e-07),
    12: (0.0, -9.992e-02, 2.511e-02, -3.639e-03, 1.96e-04, 8.694e-06, -1.728e-06, 6.77e-08),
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
