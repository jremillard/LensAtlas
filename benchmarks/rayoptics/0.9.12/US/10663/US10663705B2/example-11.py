"""US10663705B2/example-11: camera lens, 13 elements, 14.43 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 14.43 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.0, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (20.802, 1.5, (1.497, 81.61)),
    (13.402, 4.91, None),
    (37.068, 5.17, (2.001, 29.14)),  # 5
    (-39.405, 1.04, (1.72916, 54.68)),
    (18.277, 5.82, None),
    (-13.946, 1.2, (1.85478, 24.8)),
    (56.512, 5.37, (1.72916, 54.68)),
    (-22.225, 0.4, None),  # 10
    (260.055, 4.5, (2.001, 29.14)),
    (-28.48, 0.4, None),
    (38.666, 5.75, (1.72916, 54.68)),
    (-27.911, 1.2, (2.001, 29.14)),
    (-110.215, 1.0, None),  # 15
    (0.0, 4.1, None),  # 16: stop
    (51.126, 1.2, (1.88202, 37.22)),
    (20.989, 10.16, None),
    (39.897, 7.31, (1.497, 81.61)),
    (-17.627, 0.2, None),  # 20
    (-24.28, 1.0, (1.84666, 23.78)),
    (-40.202, 2.1, None),
    (42.775, 3.33, (1.72916, 54.68)),
    (-701.792, 11.0, None),
    (0.0, 4.0, (1.51633, 64.14)),  # 25
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.08846e-05, -6.3923e-07, 1.13258e-09),
    4: (0.0, 9.92883e-05, -6.83159e-07, -4.3242e-10),
    17: (0.0, -8.41322e-06, 1.44375e-07, -3.49169e-10),
    18: (0.0, -6.1447e-06, 1.2223e-07, 3.8484e-12),
    19: (0.0, 3.94883e-07, 1.27238e-08, -1.35175e-10),
    20: (0.0, 2.80722e-05, 1.95944e-08, -4.00034e-12),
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
