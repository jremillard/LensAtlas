"""US8427569B2/example-2: miniature camera lens, 5 elements, 5.54 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.54 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.72, 0.96, (1.5447, 56.2)),  # 1
    (-23.558, 0.03, None),
    (0.0, 0.07, None),  # 3: stop
    (47.467, 0.3, (1.632, 23.4)),
    (2.945, 0.61, None),  # 5
    (-6.119, 0.64, (1.632, 23.4)),
    (-5.324, 0.36, None),
    (-1.991, 0.68, (1.5447, 56.2)),
    (-1.322, 0.45, None),
    (-14.605, 0.5, (1.5447, 56.2)),  # 10
    (2.385, 0.6, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.662708, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.053402, -4.5821e-03, -4.1569e-03, -3.1982e-03, 6.0924e-04, -7.3947e-04, -5.563e-04),
    2: (30.0, -1.1722e-02, 6.4982e-03, 1.3633e-03, -7.2007e-03, -1.5553e-03, 1.9025e-03),
    4: (-30.0, 3.2885e-03, 4.4481e-02, -1.9144e-02, 7.8797e-03, -3.7681e-04, 1.0763e-04),
    5: (-0.65507, 2.9332e-02, 5.5075e-02, -2.1644e-02, 1.0862e-02, 2.076e-02, -1.001e-03),
    6: (7.0484, -6.005e-02, -2.7703e-02, 7.265e-03, -5.1157e-03, -4.3306e-03, -6.8395e-03),
    7: (11.434, -1.9137e-02, -9.5346e-03, 4.5815e-03, 1.8352e-05, -9.8397e-04, 2.0748e-04),
    8: (-1.5781, -6.3011e-03, 1.7851e-03, 8.1541e-04, 4.5137e-05, -1.2833e-05, -3.3164e-06),
    9: (-2.8206, -3.6014e-02, 1.75e-02, -2.7665e-03, 3.5659e-04, -1.2952e-05, -4.4673e-06),
    10: (14.737, -3.9323e-02, 1.029e-02, -5.2607e-04, -1.9505e-04, 3.7292e-05, -1.9742e-06),
    11: (-13.974, -3.9548e-02, 6.8986e-03, -9.0503e-04, 8.031e-05, -5.931e-06, 2.7988e-07),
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
