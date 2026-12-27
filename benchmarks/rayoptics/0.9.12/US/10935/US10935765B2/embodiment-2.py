"""US10935765B2/embodiment-2: miniature camera lens, 6 elements, 3.887 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.887 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.167, None),  # 1: stop
    (2.318, 0.318, (2.1002, 38)),
    (3.811, 0.065, None),
    (7.703, 0.559, (1.5604, 55.9)),
    (16.983, 0.032, None),  # 5
    (4.567, 0.232, (1.7525, 23.5)),
    (2.826, 0.177, None),
    (12.152, 0.547, (1.618, 55.8)),
    (-7.246, 0.426, None),
    (-3.85, 0.371, (2.0944, 21.4)),  # 10
    (-11.418, 0.194, None),
    (1.44, 1.021, (1.5098, 55.7)),
    (1.602837, 0.425, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.417, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0027479, -1.2259852e-02, -1.635188e-03, -1.4416159e-02, 1.5492443e-02, -8.453394e-03, 4.970619e-03, -2.886112e-03),
    3: (8.6438, -1.0237028e-02, -4.5259998e-02, 3.3096286e-02, 2.478728e-03, -1.4221174e-02, 3.278532e-03, -1.406688e-03),
    4: (22.023, 4.4692593e-02, -2.91789e-02, 1.1048294e-02, 3.971712e-02, -3.1319045e-02, -5.919943e-03, -2.612296e-03),
    5: (-1743.6, -3.999149e-02, 1.232825e-03, -1.3967642e-01, 7.0379225e-02, 1.4740211e-02, -1.4919542e-02, 1.14996e-04),
    6: (-0.15314, -1.3021914e-01, 2.321729e-03, -3.3216454e-02, -3.0448187e-02, 8.6982332e-02, -3.1969116e-02, 2.199001e-03),
    7: (-10.668, -4.305134e-03, 4.6071244e-02, -1.320496e-01, 1.9569076e-01, -1.2631238e-01, 3.3629867e-02, 6.31569e-04),
    8: (49.567, 6.789214e-03, -1.8546177e-02, 7.2533722e-02, -5.3676607e-02, -3.298092e-03, 2.3701832e-02, -9.39694e-03),
    9: (-20.943, -4.226972e-03, -7.5054662e-02, 1.2496556e-01, -9.7096302e-02, 4.2828466e-02, -6.534831e-03, -4.51849e-04),
    10: (-12.252, 1.1104743e-01, -2.9245259e-01, 3.9624069e-01, -4.3858062e-01, 3.0443105e-01, -1.1624757e-01, 1.7754127e-02),
    11: (41.979, -1.0335226e-01, 2.0960992e-01, -2.6245658e-01, 1.7457075e-01, -6.5166787e-02, 1.27e-02, -9.95e-04),
    12: (-11.182, -1.0335226e-01, 3.0726087e-02, -3.438363e-03, -1.33379e-05, 3.94e-05, 2.48e-06, -7.08e-07),
    13: (-4.8348, -1.293307e-01, 1.5734564e-02, -2.67149e-03, 1.83597e-04, 3.26e-06, -6.07e-07, -1.85e-08),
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
