"""US8792186B2/example-3: miniature camera lens, 3 elements, 1.7 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.7 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.194, 0.307, (1.5351, 56.1)),  # 1: stop
    (-102.226, 0.515, None),
    (-0.983, 0.258, (1.5351, 56.1)),
    (-0.899, 0.026, None),
    (0.636, 0.334, (1.5351, 56.1)),  # 5
    (0.522, 0.27, None),
    (0.0, 0.21, (1.5163, 64.1)),
    (0.0, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.175, 7.502e-03, 1.327e+00, -2.634e+01, 8.009e+01, 3.973e+01, 7.143e+02, 0.0),
    2: (-3911000.0, 8.092e-02, -4.4e+00, 1.353e+01, -2.213e+01, -1.271e+01, -2.549e+01, 0.0),
    3: (-20.52, -1.06e-01, 6.837e+00, -9.128e+01, 4.858e+02, -1.486e+03, 2.741e+03, -2.32e+03),
    4: (0.7532, 1.177e+00, -2.841e+00, 6.766e-01, 1.016e+01, 6.084e+00, 1.07e+01, -2.042e+01),
    5: (-2.887, -9.25e-01, -6.394e-01, 5.661e-01, 2.338e+00, -2.299e-01, -1.546e+00, -1.727e+00),
    6: (-2.155, -1.029e+00, 1.033e+00, -5.304e-01, -4.247e-02, -1.399e-01, 5.031e-01, -2.824e-01),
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
