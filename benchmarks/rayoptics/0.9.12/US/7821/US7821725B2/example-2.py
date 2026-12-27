"""US7821725B2/example-2: camera lens, 4 elements, 2.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.93 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.934, 0.25, (1.513, 55)),  # 1
    (0.0, 0.35, (1.47, 65)),  # 2: stop
    (0.0, 0.05, (1.59, 30)),
    (1.785, 0.99, None),
    (1.664, 0.14, (1.567, 38)),  # 5
    (0.0, 0.3, (1.47, 65)),
    (0.0, 0.16, (1.567, 38)),
    (1.4, 0.2, None),
    (0.0, 0.5, (1.5163, 64)),
    (0.0, 0.3, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.28921, 1.0354e-02, 1.3115e+00, -1.1154e+01, 5.907e+01, -1.6371e+02, 1.8515e+02),
    4: (8.4365, -2.9409e-02, 1.4598e+00, -7.5399e+00, -7.9715e+00, 1.5651e+02, -3.3784e+02),
    5: (-23.616, 1.4685e-01, -6.4975e-01, 8.5785e-01, -5.6879e-01, 1.5928e-01, -9.3708e-03),
    8: (-10.418, 2.3581e-02, -1.5025e-01, 7.9662e-02, -3.5254e-03, -1.2075e-02, 2.9288e-03),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
