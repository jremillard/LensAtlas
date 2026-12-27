"""US8730594B2/table-4: miniature camera lens, 4 elements, 3.254 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.254 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.390283, 0.6, (1.534383, 56.2012)),  # 1: stop
    (-3.36177, 0.05, None),
    (-3.40699, 0.3, (1.61422, 25.5765)),
    (4.860116, 0.571, None),
    (-2.0427, 0.604, (1.544135, 55.9763)),  # 5
    (-0.74176, 0.097, None),
    (-66.6666, 0.4, (1.534383, 56.2012)),
    (0.930527, 0.3, None),
    (0.0, 0.3, (1.516798, 64.1983)),
    (0.0, 0.692804, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.193e-02, -1.957e-02, -1.86564e-01, 7.36126e-01, -1.94079e+00, 1.800171e+00, 0.0),
    2: (0.0, 2.33877e-01, -8.2902e-01, 1.33872e-01, 6.16611e-01, 8.8397e-02, -7.5814e-01, 0.0),
    3: (0.0, 4.0175e-01, -9.9147e-01, 6.4008e-02, 3.737553e+00, -8.71176e+00, 8.06443e+00, 0.0),
    4: (0.0, 2.31036e-01, -1.1402e-01, -1.25906e+00, 5.073e+00, -7.88182e+00, 4.95788e+00, 0.0),
    5: (0.0, -3.14e-03, -6.925e-02, -2.2973e-01, 5.00472e-01, 5.45578e-01, -2.42023e+00, 0.0),
    6: (0.0, 6.99389e-01, -1.18383e+00, 1.719871e+00, -1.26434e+00, 4.41837e-01, 0.0, 0.0),
    7: (-0.60024, -1.5423e-01, -7.843e-02, 2.50205e-01, -2.117e-01, 8.0131e-02, -1.123e-02, 0.0),
    8: (0.0, -2.1551e-01, 2.16347e-01, -2.0344e-01, 1.30067e-01, -5.224e-02, 1.02e-02, -5.13e-04),
    9: (-7.42076, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.133872, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
