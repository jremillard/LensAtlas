"""US9746638B2/example-5: camera lens, 13 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.66618, 0.109, (1.90366, 31.31)),  # 1
    (2.32521, 0.003, None),
    (0.49859, 0.042, (1.43875, 94.94)),
    (0.27026, 0.186, None),
    (-0.47502, 0.034, (1.6668, 33.05)),  # 5
    (0.79306, 0.008, None),
    (1.08352, 0.088, (1.691, 54.82)),
    (-0.37047, 0.04, None),
    (-0.27869, 0.034, (1.80518, 25.42)),
    (1.04828, 0.128, (1.91082, 35.25)),  # 10
    (-0.39341, 0.003, None),
    (1.26997, 0.034, (1.91082, 35.25)),
    (13.57534, 0.003, None),
    (0.0, 0.082, None),  # 14: stop
    (-2.24435, 0.034, (1.89286, 20.36)),  # 15
    (-0.86537, 0.034, (1.881, 40.14)),
    (1.14123, 0.01, None),
    (-4.11205, 0.034, (1.7432, 49.29)),
    (-2.76622, 0.604, None),
    (-13.72277, 0.066, (1.43875, 94.94)),  # 20
    (-0.72467, 0.003, None),
    (0.59499, 0.083, (1.48749, 70.24)),
    (-23.06729, 0.003, None),
    (0.57517, 0.063, (1.54072, 47.23)),
    (0.3627, 0.384, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (278.45507, 1.4495994e+01, 1.2274345e+02, -2.1097548e+03, 2.3428469e+04),
    19: (-498.969, 1.1336837e+01, 1.9652043e+02, -2.7107758e+03, 2.8670177e+04),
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
