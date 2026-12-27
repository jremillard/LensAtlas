"""US10107993B2/example-8: miniature camera lens, 5 elements, 0.7 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.7 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.416, 0.9, (1.883, 40.76)),  # 1
    (3.953, 3.43, None),
    (43.521, 1.76, (1.52559, 56.45)),
    (1.544, 1.6, None),
    (6.852, 2.3, (1.61421, 25.6)),  # 5
    (-4.134, 2.18, None),
    (0.0, 0.32, None),  # 7: stop
    (3.09, 1.8, (1.52559, 56.45)),
    (-1.19, 0.2, None),
    (-4.302, 0.7, (1.61421, 25.6)),  # 10
    (12.162, 0.3, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.51633, 64.14)),
    (0.0, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.28114e-02, -2.02022e-03, 1.16923e-04, -2.48116e-06),
    4: (-0.754, 5.39837e-03, -8.85606e-03, 1.10633e-03, -6.18777e-05),
    5: (0.0, 2.98401e-03, 9.43212e-04, -1.72887e-04, 3.47897e-06),
    6: (0.0, 1.26769e-02, -1.06519e-03, 3.01848e-05, -4.69167e-07),
    8: (0.0, -2.98223e-02, -4.85028e-03, 1.79517e-02, -2.32426e-03),
    9: (-0.772, 9.59927e-02, -2.25784e-02, -1.94755e-02, 1.2964e-02),
    10: (0.0, 2.43671e-02, -3.31337e-02, -1.38058e-02, 8.27829e-03),
    11: (0.0, 2.57114e-02, -3.06656e-02, 4.72342e-03, 2.58777e-04),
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
