"""US11347030B2/table-37: miniature camera lens, 7 elements, 4.361 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.361 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.368, 0.454, (1.678, 55.3)),  # 1
    (26.231, 0.085, None),
    (0.0, -0.035, None),  # 3: stop
    (68.151, 0.447, (1.545, 56)),
    (-15.443, 0.065, None),  # 5
    (3.535, 0.27, (1.671, 19.5)),
    (2.478, 0.557, None),
    (-194.992, 0.603, (1.545, 56)),
    (-6.045, 0.231, None),
    (-1.641, 0.359, (1.671, 19.5)),  # 10
    (-2.568, 0.059, None),
    (2.214, 0.679, (1.545, 56)),
    (4.192, 0.45, None),
    (1.948, 0.65, (1.545, 56)),
    (1.416, 0.394, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.581, None),
    (0.0, -0.001758, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -3.44743e-02, 6.74888e-03, -2.96218e-02, 1.55924e-02, -2.21316e-03, 0.0, 0.0, 0.0),
    2: (0.0, -6.27155e-02, -5.09915e-03, 2.72039e-02, -1.52393e-02, 3.28068e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.11696e-02, -2.28545e-02, 7.69463e-02, -5.26124e-02, 1.40864e-02, -1.09968e-03, 0.0, 0.0),
    5: (0.0, 9.286e-03, -9.71708e-03, -9.62688e-03, 5.24733e-03, -9.1593e-04, 2.48834e-04, 0.0, 0.0),
    6: (0.0, -7.32015e-02, 2.60355e-02, -1.4495e-02, 5.26982e-03, 1.39273e-03, -6.60225e-04, 0.0, 0.0),
    7: (0.0, -8.04783e-02, 4.62935e-02, -3.49531e-02, 2.27973e-02, -7.83022e-03, 1.17663e-03, 0.0, 0.0),
    8: (0.0, -3.26817e-02, -6.23032e-03, 2.17401e-03, -4.85828e-03, 1.71949e-03, 2.96148e-04, 0.0, 0.0),
    9: (0.0, -7.74378e-02, 6.26289e-02, -6.82425e-02, 4.92366e-02, -1.83752e-02, 2.63725e-03, 0.0, 0.0),
    10: (0.0, 4.05724e-02, 3.09326e-04, 3.80031e-02, -3.48428e-02, 1.94087e-02, -6.10262e-03, 7.94906e-04, 0.0),
    11: (0.0, -3.86026e-02, 2.0506e-02, 2.28231e-02, -2.75874e-02, 1.36669e-02, -3.27438e-03, 3.04947e-04, 0.0),
    12: (-1.0, -6.18155e-02, 3.38178e-02, -1.91914e-02, 5.51249e-03, -8.64167e-04, 6.82043e-05, -2.05288e-06, 0.0),
    13: (0.0, 1.02626e-02, -1.73677e-03, -4.53206e-03, 1.73567e-03, -2.91549e-04, 2.41326e-05, -7.96272e-07, 0.0),
    14: (-1.0, -1.72955e-01, 5.19549e-02, -1.06579e-02, 1.52322e-03, -1.36015e-04, 6.61824e-06, -1.32761e-07, 0.0),
    15: (-1.0, -1.72321e-01, 6.08467e-02, -1.69687e-02, 3.18908e-03, -3.87618e-04, 2.95229e-05, -1.28364e-06, 2.41956e-08),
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
