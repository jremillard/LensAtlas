"""US8630047B2/example-2: miniature camera lens, 3 elements, 2.84 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.84 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.044, 0.493, (1.525, 56)),
    (5.516, 0.459, None),
    (-1.873, 0.285, (1.6142, 26)),
    (400.0, 0.215, None),  # 5
    (1.385, 0.944, (1.525, 56)),
    (2.189, 0.3, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.347, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.309e-02, -2.848e-01, 9.845e-01, -1.557e+00, 0.0, 0.0, 0.0),
    3: (0.0, 5.838e-02, -8.978e-01, 2.578e+00, -3.913e+00, 0.0, 0.0, 0.0),
    4: (0.0, -6.303e-01, 1.125e-01, 1.378e+01, -7.863e+01, 1.811e+02, -1.588e+02, 0.0),
    5: (0.0, -1.265e+00, 3.276e+00, -2.877e+00, -4.312e+00, 1.396e+01, -9.223e+00, 0.0),
    6: (-16.25, -4.316e-01, 1.787e-01, 7.797e-02, -1.609e-04, -2.866e-01, -1.022e-02, 2.027e-01),
    7: (0.6889, -2.528e-01, 6.7e-02, -1.538e-02, -9.951e-03, 2.211e-03, 2.013e-03, -8.866e-04),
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
