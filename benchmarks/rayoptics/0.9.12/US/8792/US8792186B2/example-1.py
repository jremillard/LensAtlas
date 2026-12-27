"""US8792186B2/example-1: miniature camera lens, 3 elements, 1.54 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.54 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.994, 0.43, (1.5351, 56.1)),  # 1: stop
    (-122.694, 0.327, None),
    (-1.105, 0.269, (1.5351, 56.1)),
    (-1.024, 0.045, None),
    (0.596, 0.267, (1.5351, 56.1)),  # 5
    (0.504, 0.27, None),
    (0.0, 0.21, (1.5163, 64.1)),
    (0.0, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.452, 1.166e-01, 1.584e+00, -2.089e+01, 3.423e+01, -5.938e+02, 5.115e+03, 0.0),
    2: (0.0, 2.511e-01, -7.503e+00, 5.877e+00, 1.418e+01, 2.434e+02, -1.55e+03, 0.0),
    3: (-32.39, -3.275e-01, 5.472e+00, -9.507e+01, 4.654e+02, -1.601e+03, 2.496e+03, -1.178e+03),
    4: (0.901, 1.547e+00, -4.148e+00, -1.371e+00, 1.103e+01, 9.838e+00, 1.64e+01, -2.127e+01),
    5: (-1.707, -1.048e+00, -6.193e-01, 6.707e-01, 2.123e+00, -8.898e-01, -1.673e+00, 4.821e-01),
    6: (-1.629, -1.271e+00, 1.2e+00, -5.576e-01, -9.666e-02, -1.333e-01, 5.41e-01, -3.105e-01),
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
