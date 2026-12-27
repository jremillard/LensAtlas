"""US9541735B2/example-3: miniature camera lens, 4 elements, 0.626 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.626 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.424, 1.472, (1.5438, 55.57)),  # 1
    (5.702, 2.324, None),
    (9.991, 0.852, (1.5438, 55.57)),
    (1.015, 2.588, None),
    (2.193, 1.478, (1.6142, 25.58)),  # 5
    (6.423, 0.478, None),
    (0.0, 0.061, None),  # 7: stop
    (23.806, 0.903, (1.5438, 55.57)),
    (-0.84, 1.584, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4276, -1.679e-03, -8.67e-07, -6.639e-07, 7.987e-08, -3.45e-09, 0.0),
    3: (2.937, 3.45e-03, -4.193e-04, 1.455e-05, -1.47e-07, -2.54e-09, 0.0),
    4: (-1.068, 7.515e-02, -4.103e-03, 8.355e-03, 3.959e-04, -1.212e-04, 0.0),
    5: (1.458, 1.636e-02, 4.456e-03, 2.394e-03, 2.706e-03, -5.899e-04, 0.0),
    6: (56.39, 1.363e-01, 1.682e-01, 4.825e-01, -1.939e+00, 2.452e+00, -4.488e-01),
    8: (0.0, -2.086e-01, -8.477e-01, -4.918e+00, -1.82e+00, 2.464e+02, 1.414e+03),
    9: (-0.826, -3.34e-02, -6.119e-02, -1.11e-01, -1.362e-01, -5.222e-02, 0.0),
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
