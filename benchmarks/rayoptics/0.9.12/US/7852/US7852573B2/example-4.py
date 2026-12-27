"""US7852573B2/example-4: miniature camera lens, 2 elements, 1.339 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.339 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (0.723, 0.28, (1.509, 56.2)),
    (1.303, 0.168, None),
    (1.119, 0.468, (1.509, 56.2)),
    (-20.0, 0.1, None),  # 5
    (0.0, 0.3, (1.562, 64.17)),
    (0.0, 0.486096, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.388, -2.128e-01, -3.206e+01, 4.118e+02, -7.724e+02, 0.0),
    3: (-50.89, -1.266e+00, 1.424e+01, -3.766e+02, 1.954e+03, 0.0),
    4: (-37.36, -1.053e+00, 1.175e+00, -3.507e+01, -9.363e+01, -2.921e+03),
    5: (0.0, 1.107e-01, -1.21e+00, 3.455e-01, -4.553e+00, 1.581e+00),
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
