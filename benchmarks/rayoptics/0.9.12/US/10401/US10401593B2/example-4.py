"""US10401593B2/example-4: camera lens, 9 elements, 12.306 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.306 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.32605, 1.083, (1.59551, 39.24)),  # 1
    (9.95449, 2.364, None),
    (27.75421, 2.5, (1.56867, 58.27)),
    (8.15865, 7.782, None),
    (30.03253, 4.19, (1.8515, 40.78)),  # 5
    (-19.04516, 1.947, (1.51742, 52.43)),
    (12152868.5454, 10.044, None),
    (0.0, 1.16, None),  # 8: stop
    (18.14911, 3.563, (1.7725, 49.6)),
    (-105.13419, 0.619, None),  # 10
    (144.23785, 1.0, (1.84666, 23.78)),
    (13.11875, 1.36, None),
    (-100.0, 4.061, (1.618, 63.33)),
    (-8.37026, 1.0, (1.85026, 32.27)),
    (-16.45248, 0.1, None),  # 15
    (30.75252, 7.0, (1.8515, 40.78)),
    (-69.9777, 13.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 0.839, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 2.1684043e-20, 2.8580317e-05, 1.0933266e-05, -3.941442e-06, -3.0942845e-07, 1.7176164e-07, -5.5695235e-09, -2.9267721e-09, 4.8796545e-10, -1.5224301e-11, -1.1405809e-11, 1.3987927e-12, 1.3091627e-13, -2.24006e-14, -7.5684471e-16, 1.5747319e-16, 1.7647928e-18, -4.2486411e-19),
    4: (0.0, -2.7755576e-18, -5.7408451e-04, 6.2225531e-04, -3.0008983e-04, 3.3980995e-05, 1.7782192e-05, -5.6261782e-06, -1.1178004e-07, 2.309575e-07, -1.4725651e-08, -4.6505765e-09, 4.8765505e-10, 5.0623508e-11, -6.7515145e-12, -2.8627614e-13, 4.4722692e-14, 6.6073596e-16, -1.1620259e-16),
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
