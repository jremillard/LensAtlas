"""US8730594B2/table-11: miniature camera lens, 4 elements, 3.604 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.604 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.490339, 0.6614, (1.534622, 56.1603)),
    (-2.324958, 0.03, None),
    (-4.042434, 0.3, (1.583716, 30.1305)),
    (2.201408, 0.701, None),  # 5
    (-1.583639, 0.5085, (1.544135, 55.9763)),
    (-0.751247, 0.1164, None),
    (-42.74573, 0.4374, (1.534622, 56.1603)),
    (1.271466, 0.3, None),
    (0.0, 0.3, (1.516798, 64.1983)),  # 10
    (0.0, 0.2, None),
    (0.0, 0.4, (1.516798, 64.1983)),
    (0.0, 0.4494938, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.3658e-02, 4.84639e-02, -2.25074e-01, 2.707781e-01, -4.33202e-01, 2.50519e-01, 0.0),
    3: (0.0, 3.284626e-01, -9.13849e-01, 1.0778441e+00, -9.85615e-01, 7.073337e-01, 0.0, 0.0),
    4: (0.0, 3.446185e-01, -8.51097e-01, 4.262523e-01, 9.950231e-01, -1.007192e+00, 3.421772e-01, 0.0),
    5: (0.0, 6.52949e-02, -5.086e-02, -1.46686e-01, 4.46358e-01, 5.34493e-02, -4.72957e-01, 1.83748e-01),
    6: (0.0, -1.88147e-01, 3.436735e-01, -3.35366e-01, 6.48112e-02, 4.677363e-01, -4.15341e-01, 0.0),
    7: (-0.988826, 2.827855e-01, -3.9066e-01, 3.75454e-01, -7.3769e-02, -6.741e-03, -7.921e-03, 0.0),
    8: (0.0, -1.5208e-02, -4.987e-03, 3.9201e-03, -6.52e-04, 0.0, 0.0, 0.0),
    9: (-10.47395, -1.13765e-01, 5.79687e-02, -2.7291e-02, 6.6793e-03, -7.1e-04, 0.0, 0.0),
    13: (1.0778441, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
