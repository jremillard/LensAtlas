"""US8879163B2/embodiment-1: camera lens, 7 elements, 11.007 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 11.007 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-72.2917, 0.5, (1.851348, 40.1045)),  # 1
    (16.0439, 3.876, None),
    (24.5281, 2.07, (2.0027, 19.317)),
    (52.7, 25.677, None),
    (0.0, 0.0, None),  # 5: stop
    (12.1278, 3.15, (1.77376, 47.167)),
    (114.0, 0.138, None),
    (16.3964, 3.75, (1.83481, 42.7207)),
    (-23.5538, 0.851, (1.7552, 27.5305)),
    (7.0649, 3.24, None),  # 10
    (9.8285, 3.45, (1.592014, 67.0227)),
    (13.0352, 5.953, None),
    (68.7924, 3.05, (1.592014, 67.0227)),
    (-23.3099, 5.065, None),
    (0.0, 0.3, (1.516798, 64.1983)),  # 15
    (0.0, 0.15, None),
    (0.0, 0.5, (1.556708, 58.5624)),
    (0.0, 1.0, None),
    (0.0, 0.033233, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.27013e-05, 2.33648e-07, -1.18572e-09, 2.70274e-12),
    2: (0.0, -3.15446e-05, 1.57628e-07, -5.07497e-10, 9.20126e-13),
    6: (0.0, -5.93351e-05, 3.90662e-07, -1.58802e-08, 3.16018e-10),
    7: (0.0, -1.09305e-05, 7.4806e-07, -1.07073e-08, 2.98355e-10),
    11: (0.0, 2.93742e-05, 3.24622e-06, -7.05936e-08, 2.04068e-09),
    12: (0.0, 1.82865e-04, 6.01753e-06, -1.65902e-07, 5.31568e-09),
    13: (0.0, 3.25663e-06, 2.78857e-07, -5.22524e-09, 5.52448e-11),
    14: (0.0, 5.699e-05, -5.04925e-07, 1.73218e-09, 3.14415e-11),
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
