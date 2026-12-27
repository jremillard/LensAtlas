"""US9377607B2/example-4: wide-angle lens, 13 elements, 10.31 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 10.31 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.9966, 1.6998, (1.754999, 52.32)),  # 1
    (13.3598, 2.4998, None),
    (18.5184, 1.4999, (1.7433, 49.33)),
    (9.3336, 7.7314, None),
    (-48.8351, 1.3, (1.592824, 68.63)),  # 5
    (37.3049, 0.3426, None),
    (25.9395, 3.8767, (1.882997, 40.76)),
    (-90.4402, 18.33, None),
    (0.0, 1.3, None),  # 9: stop
    (16.6667, 0.8102, (1.834, 37.16)),  # 10
    (8.4279, 4.0002, (1.595509, 39.24)),
    (118.8185, 5.84, None),
    (35.7161, 0.71, (1.804, 46.58)),
    (9.1398, 3.5002, (1.618, 63.33)),
    (97.6626, 2.47, None),  # 15
    (24.6962, 5.5528, (1.497103, 81.56)),
    (-15.3075, 1.2998, None),
    (49.8831, 0.9098, (1.816, 46.62)),
    (12.3856, 7.8526, (1.496999, 81.54)),
    (-13.3928, 0.1998, None),  # 20
    (-12.5, 0.9998, (1.696799, 55.46)),
    (-499.9123, 2.0, None),
    (-79.7491, 3.4998, (1.696797, 55.53)),
    (-39.3959, 5.0, None),
    (0.0, 2.85, (1.516798, 64.2)),  # 25
    (0.0, 8.1488, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -1.3817779e-19, 4.4410157e-04, -6.1920288e-05, 9.2176527e-07, 3.4039567e-07, -1.9428313e-08, -7.6823472e-10, 7.5852151e-11, 7.8722766e-13, -1.1850724e-13),
    4: (-1.44666424, 3.7470548e-19, 6.1959628e-04, -6.9016759e-05, -1.0157498e-06, 6.3342403e-07, -2.9377138e-08, -2.83024e-09, 2.5958657e-10, 3.5359267e-12, -6.2174234e-13),
    16: (0.0, 1.4985194e-19, -6.7428391e-05, -9.218898e-06, -1.7400671e-06, 7.6282519e-07, -3.2464143e-08, -1.0820187e-08, 7.450068e-10, 4.5312369e-11, -2.9810237e-12),
    17: (0.0, 0.0, -1.006567e-04, -1.5716077e-05, 3.9221834e-06, -2.9164884e-07, -9.5812239e-09, 5.8031148e-09, -5.805462e-10, -2.6351579e-11, 4.0629559e-12),
    21: (0.0, 0.0, -4.6486987e-04, 8.4542128e-05, 4.3816463e-06, -9.7804657e-07, -4.7988906e-08, 5.9074552e-09, 4.2567871e-10, -1.3137637e-11, -1.3261204e-12),
    22: (0.0, 0.0, -3.5481301e-04, 8.6762538e-05, 2.6510699e-06, -1.2095651e-06, 3.2456981e-09, 7.3230369e-09, -6.7832519e-11, -1.6363737e-11, 5.6302149e-14),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
