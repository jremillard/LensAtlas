"""US11209628B2/embodiment-2: miniature camera lens, 7 elements, 4.966 mm, f/1.55. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.966 / 1.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.588, None),  # 1: stop
    (2.156, 0.929, (1.5462, 55.82)),
    (4.549, 0.043, None),
    (3.009, 0.254, (1.6667, 20.53)),
    (3.018, 0.529, None),  # 5
    (-148.808, 0.265, (1.6667, 20.53)),
    (7.318, 0.068, None),
    (15.557, 0.58, (1.8592, 40.65)),
    (-22.935, 0.495, None),
    (3.724, 0.322, (1.6407, 23.82)),  # 10
    (2.341, 0.098, None),
    (2.167, 0.485, (1.5462, 55.82)),
    (4.506, 0.215, None),
    (2.647, 0.793, (1.7997, 39.66)),
    (1.891, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.514, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42824, -4.1096e-03, -4.1564e-03, 4.6301e-05, 6.5445e-04, -7.5835e-04, 1.7462e-04, -3.269e-05),
    3: (-59.268, -4.8027e-02, 3.7659e-02, -1.8547e-02, 5.5274e-03, -1.4487e-03, 3.2671e-04, -3.5541e-05),
    4: (2.0717, -1.2063e-01, 7.1419e-02, -3.0154e-02, 7.7597e-03, -3.4177e-04, -5.3395e-04, 2.2062e-04),
    5: (3.4957, -2.5314e-02, -2.4126e-02, 6.0754e-02, -8.4725e-02, 6.7209e-02, -2.9356e-02, 5.3148e-03),
    6: (441.96, -5.3571e-02, 6.6396e-02, -1.5914e-01, 1.7647e-01, -1.1485e-01, 4.0005e-02, -5.4358e-03),
    7: (-373.96, -4.2823e-02, 1.0666e-01, -2.0335e-01, 1.8617e-01, -9.87e-02, 3.0826e-02, -4.1797e-03),
    8: (-436.66, -6.417e-02, 9.6102e-02, -1.1049e-01, 6.6952e-02, -1.9161e-02, 2.2677e-03, -3.481e-05),
    9: (-188.27, -5.9097e-02, 3.9529e-02, -3.0953e-02, 1.1216e-02, 7.2674e-04, -1.4888e-03, 2.7873e-04),
    10: (-149.67, -3.8955e-03, -1.3251e-02, 3.9226e-02, -4.2019e-02, 1.8814e-02, -3.915e-03, 3.1482e-04),
    11: (-23.802, -1.0856e-01, 5.576e-02, 1.5203e-02, -3.2569e-02, 1.4377e-02, -2.6897e-03, 1.8727e-04),
    12: (-8.1352, 2.9353e-02, -1.0526e-01, 9.0067e-02, -4.1298e-02, 9.8099e-03, -1.1585e-03, 5.5161e-05),
    13: (-210.39, 7.9131e-02, -1.2742e-01, 7.5807e-02, -2.5289e-02, 4.7342e-03, -4.5793e-04, 1.7788e-05),
    14: (-24.498, -1.5249e-01, 4.7246e-02, -4.9693e-03, -1.8047e-04, 8.6322e-05, -7.0931e-06, 1.9312e-07),
    15: (-9.0859, -8.6267e-02, 3.4904e-02, -8.2777e-03, 1.168e-03, -9.6833e-05, 4.3842e-06, -8.4455e-08),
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
