"""US10082648B2/table-37: camera lens, 6 elements, 6.27 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.27 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.563, 2.893, (1.58913, 61.3)),  # 1
    (2.756, 3.376, None),
    (-6.672, 2.247, (1.85135, 40.1)),
    (-6.399, -0.434, None),
    (0.0, 3.102, None),  # 5: stop
    (62.161, 3.123, (1.59282, 68.6)),
    (-8.555, 0.1, None),
    (12.136, 3.189, (1.83481, 42.7)),
    (-15.408, 0.8, (1.94595, 18)),
    (20.604, 0.409, None),  # 10
    (14.263, 4.115, (1.55332, 71.7)),
    (-135.674, 3.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -8.99891e-04, -5.60232e-05, 4.18669e-07, 1.19427e-07, -4.20148e-09, 4.38636e-11),
    2: (-1.0, -2.00874e-03, -8.11287e-05, -3.54775e-05, 9.91674e-06, -8.21335e-07, 2.5729e-08),
    3: (-1.0, -2.28195e-03, 7.94055e-05, -3.97875e-05, 7.22797e-06, -4.44e-07, 0.0),
    4: (-1.0, -9.54252e-04, 2.96517e-05, -6.27985e-06, 7.83979e-07, -3.51431e-08, 0.0),
    12: (0.0, -2.53188e-04, 2.31737e-05, -1.48152e-06, 4.24313e-08, -3.95478e-10, 0.0),
    13: (0.0, -1.62301e-03, 1.05056e-04, -2.80912e-06, -1.56731e-08, 1.82684e-09, 0.0),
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
