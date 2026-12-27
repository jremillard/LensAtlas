"""US8203796B2/example-4: miniature camera lens, 5 elements, 4.37 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.449, 0.55, (1.53071, 55.71)),
    (-6.171, 0.06, None),
    (5.948, 0.33, (1.63494, 23.91)),
    (1.443, 0.28, None),  # 5
    (19.919, 0.34, (1.60352, 28.21)),
    (-19.991, 0.43, None),
    (-2.719, 0.34, (1.60352, 28.21)),
    (-1.699, 0.7, None),
    (-1.722, 0.81, (1.53071, 55.71)),  # 10
    (-11.154, 0.25, None),
    (0.0, 0.2, (1.51633, 64.14)),
    (0.0, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.117, -1.18556e-03, -6.58231e-03, -2.32639e-02, 3.01692e-02),
    3: (-11.751, 7.53795e-02, -9.31862e-02, 1.1025e-01, 4.78478e-03),
    4: (-174.63, 4.88256e-02, -5.68098e-02, 1.4692e-01, -3.82802e-02),
    5: (-0.092, -1.63449e-01, 2.78687e-01, -2.5407e-01, 1.68844e-01),
    6: (41.914, -7.82489e-02, -5.97126e-02, 2.9517e-01, -1.61574e-01),
    7: (101.771, -6.86789e-02, -8.41227e-02, 1.1013e-01, 3.83175e-02),
    8: (0.915, -4.702e-02, -6.88395e-02, -2.66452e-03, -2.39501e-02),
    9: (0.332, 6.15674e-02, 2.48501e-02, -4.90039e-03, 2.29803e-03),
    10: (-1.112, 5.82775e-02, -7.14819e-03, 6.34866e-04, -4.04834e-05),
    11: (-636.32, -2.12631e-02, -1.50144e-03, -4.38711e-04, 6.36103e-05),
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
