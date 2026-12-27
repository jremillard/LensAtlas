"""US12422648B2/example-8: camera lens, 9 elements, 14.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 14.07 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.113, 1.5, (1.5286, 76.97)),  # 1
    (9.256, 4.915, None),
    (60.075, 1.555, (1.5365, 55.91)),
    (150.0, 0.15, None),
    (9.675, 2.401, (1.6142, 25.6)),  # 5
    (8.274, 1.948, None),
    (0.0, -0.127, None),  # 7: stop
    (48.017, 4.134, (1.5365, 55.91)),
    (-14.6, 0.15, None),
    (16.7, 3.7, (1.7725, 49.5)),  # 10
    (-23.826, 0.15, None),
    (-119.359, 1.494, (1.6397, 23.53)),
    (9.649, 1.301, None),
    (40.728, 4.191, (1.5443, 55.9)),
    (-19.941, 1.877, None),  # 15
    (15.62, 2.102, (1.5365, 55.91)),
    (9.345, 0.682, None),
    (15.374, 2.0, (1.5365, 55.91)),
    (11.379, 1.0, None),
    (0.0, 1.1, (1.5168, 64.17)),  # 20
    (0.0, 2.167, None),
    (0.0, 1.1, (1.5168, 64.17)),
    (0.0, 0.016, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.1437e-04, -2.0842e-05, 1.6031e-07, -1.718e-10, 0.0, 0.0),
    4: (0.0, 1.0001e-03, -3.7579e-05, 6.0728e-07, -2.0351e-09, 0.0, 0.0),
    5: (0.0, -5.973e-04, -4.8929e-06, 3.0177e-07, 1.5933e-09, 0.0, 0.0),
    6: (0.0, -1.2065e-03, 2.6722e-05, -6.5204e-07, 1.7565e-08, 0.0, 0.0),
    8: (0.0, -4.6442e-05, 1.307e-06, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 2.0741e-04, -4.4866e-06, 5.836e-08, -2.765e-09, 0.0, 0.0),
    12: (0.0, -1.4936e-04, 3.8731e-07, -9.6241e-08, 8.8747e-10, 0.0, 0.0),
    13: (0.0, -4.549e-04, 7.4718e-06, -9.4522e-08, -1.1131e-09, 0.0, 0.0),
    14: (0.0, -2.7797e-05, 2.3356e-06, 2.7937e-07, -5.7738e-09, 2.3e-12, 0.0),
    15: (0.0, -5.2475e-04, 2.3729e-05, -4.0579e-07, 7.8094e-09, -7.57e-11, 0.0),
    16: (0.0, -1.7388e-03, 1.6308e-05, 1.9461e-07, -1.0301e-08, 9.71e-11, 0.0),
    17: (0.0, -1.985e-03, 1.9144e-05, -3.7658e-08, -1.7159e-09, 1.12e-11, 0.0),
    18: (0.0, -2.2531e-03, 4.7094e-05, -4.3057e-07, 1.4452e-09, 1.29e-12, -1.07e-14),
    19: (0.0, -2.1247e-03, 5.2025e-05, -8.7394e-07, 9.0587e-09, -5.21e-11, 1.19e-13),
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
# From surface 19, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[18:-1])
)
print(json.dumps(out))
