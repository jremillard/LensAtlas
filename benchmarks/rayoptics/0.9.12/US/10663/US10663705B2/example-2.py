"""US10663705B2/example-2: camera lens, 13 elements, 12.24 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 12.24 / 1.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.851, 1.5, (1.48749, 70.23)),  # 1
    (20.176, 4.5, None),
    (22.73, 1.5, (1.497, 81.61)),
    (13.136, 4.0, None),
    (23.624, 5.1, (1.85478, 24.8)),  # 5
    (57.035, 1.21, (1.437, 95)),
    (17.122, 18.0, None),
    (-17.661, 1.2, (1.65412, 39.68)),
    (22.589, 1.0, (1.63387, 23.37)),
    (26.594, 4.54, (1.603, 65.44)),  # 10
    (-89.737, 1.1, None),
    (0.0, 1.5, None),  # 12: stop
    (35.46, 5.66, (1.7432, 49.34)),
    (-31.356, 0.2, None),
    (49.448, 6.38, (1.437, 95)),  # 15
    (-29.19, 0.94, None),
    (507.132, 1.2, (1.85478, 24.8)),
    (23.2, 4.84, None),
    (31.139, 5.5, (1.79952, 42.22)),
    (-91.759, 2.67, None),  # 20
    (54.909, 2.41, (1.91082, 35.25)),
    (29.219, 2.95, None),
    (63.079, 3.68, (1.7432, 49.34)),
    (-74.437, 11.55, None),
    (0.0, 4.0, (1.51633, 64.14)),  # 25
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.78455e-06, -1.2858e-08, 0.0),
    4: (-0.993, 1.16198e-05, -2.84717e-08, 0.0),
    13: (0.0, -1.50718e-05, 2.77101e-08, 0.0),
    14: (0.0, 2.14724e-05, 3.69792e-09, 8.79712e-11),
    23: (0.0, 2.53647e-05, 9.99169e-08, -1.35395e-10),
    24: (0.0, 4.50034e-05, 1.14644e-07, 0.0),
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
