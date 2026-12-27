"""US8792186B2/example-5: miniature camera lens, 3 elements, 1.59 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.59 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.02, 0.321, (1.497, 81.6)),  # 1: stop
    (-107.5, 0.383, None),
    (-0.99, 0.281, (1.497, 81.6)),
    (-0.877, 0.027, None),
    (0.674, 0.316, (1.5351, 56.1)),  # 5
    (0.568, 0.27, None),
    (0.0, 0.21, (1.5163, 64.1)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.514, 7.406e-02, 1.782e+00, -2.51e+01, 6.532e+01, 2.379e+01, -1.163e+02, 0.0),
    2: (10.0, -6.251e-02, -4.449e+00, 1.323e+01, -2.339e+01, -3.895e+00, -2.019e+02, 0.0),
    3: (-19.65, -6.09e-02, 5.172e+00, -9.352e+01, 5.022e+02, -1.42e+03, 2.586e+03, -2.458e+03),
    4: (0.8398, 1.434e+00, -3.704e+00, 9.132e-01, 1.35e+01, 1.382e+01, 2.136e+01, -1.017e+01),
    5: (-2.984, -8.335e-01, -7.978e-01, 2.134e-01, 2.016e+00, -3.519e-01, -9.361e-01, 7.83e-01),
    6: (-2.147, -1.03e+00, 9.282e-01, -5.74e-01, -7.834e-03, -9.665e-02, 4.986e-01, -3.503e-01),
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
