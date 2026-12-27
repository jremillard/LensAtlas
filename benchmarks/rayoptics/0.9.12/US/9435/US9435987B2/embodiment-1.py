"""US9435987B2/embodiment-1: camera lens, 10 elements, 10.2 mm, f/1.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 10.2 / 1.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-58.384, 1.2, (1.773, 49.62)),  # 1
    (14.867, 4.43, None),
    (-49.44, 1.2, (1.437, 95.1)),
    (76.488, 0.1, None),
    (40.035, 2.21, (1.946, 17.98)),  # 5
    (391.262, 14.91, None),
    (30.92, 2.27, (1.775, 49.13)),
    (84.769, 0.1, None),
    (26.342, 2.03, (1.773, 49.62)),
    (48.119, 0.1, None),  # 10
    (17.747, 3.15, (1.773, 49.62)),
    (49.471, 1.2, (2.003, 19.32)),
    (18.425, 8.26, None),
    (0.0, 2.0, None),  # 14: stop
    (16.557, 4.31, (1.862, 37.59)),  # 15
    (-32.873, 0.3, None),
    (-426.609, 1.58, (1.872, 22.51)),
    (15.832, 7.13, None),
    (22.74, 3.33, (1.773, 49.62)),
    (539.406, 5.17, None),  # 20
    (0.0, 1.0, (1.517, 64.2)),
    (0.0, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.160154e-05, 2.673509e-07, -1.529224e-09, 3.461526e-12),
    2: (-1.0, -3.48452e-05, 3.201993e-07, -9.280827e-10, 7.831004e-13),
    7: (0.0, -3.012654e-05, -1.162708e-07, 9.18705e-10, 0.0),
    8: (0.0, -1.757752e-05, -1.150191e-07, 1.103233e-09, 0.0),
    15: (0.0, -4.458744e-05, -1.505571e-07, -4.836811e-10, 0.0),
    16: (0.0, 4.001041e-05, -2.65687e-07, 7.197442e-10, 0.0),
    19: (-1.0, 2.64664e-05, 6.23864e-08, -1.731331e-09, 0.0),
    20: (0.0, 5.120252e-05, -3.43446e-07, -4.119938e-10, 0.0),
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
