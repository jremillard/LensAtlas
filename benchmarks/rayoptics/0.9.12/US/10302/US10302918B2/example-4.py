"""US10302918B2/example-4: miniature camera lens, 6 elements, 0.93 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.93 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.915, 1.3, (1.58913, 61.25)),  # 1
    (3.497, 2.173, None),
    (7.875, 0.55, (1.54442, 56)),
    (0.89, 1.254, None),
    (3.326, 1.306, (1.64, 23.5)),  # 5
    (-66.597, 0.09, None),
    (0.0, 0.72, None),  # 7: stop
    (2.961, 1.402, (1.54442, 56)),
    (-1.545, 0.04, None),
    (-1.804, 0.45, (1.64, 23.5)),  # 10
    (7.338, 0.05, None),
    (2.766, 1.905, (1.59201, 67.02)),
    (-2.08, 0.12, None),
    (0.0, 1.0, (1.517, 64.2)),
    (0.0, 1.06, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (6.862, 8.2714e-03, -6.5087e-03, 8.7721e-04, -4.7806e-05, 0.0, 0.0),
    4: (-3.4583, 5.0731e-01, -3.6609e-01, 3.0893e-01, -1.0788e-01, 0.0, 0.0),
    5: (2.1483, 3.2784e-02, 5.8456e-02, -7.1617e-02, 6.145e-02, -1.8807e-02, -2.7135e-03),
    6: (-15.0, 5.0127e-02, -9.6213e-02, 5.8326e-01, -1.2699e+00, 1.2755e+00, -5.0689e-01),
    8: (1.0073, 1.2513e-02, -5.249e-02, 6.7777e-02, -5.4449e-02, 2.3411e-02, -4.1237e-03),
    9: (-0.32127, -6.2004e-02, 7.7325e-02, -3.5078e-02, 6.349e-03, 5.1933e-04, 0.0),
    10: (-0.03989, -5.732e-02, 8.966e-02, -4.1341e-02, 2.6675e-03, 1.0593e-03, 5.6973e-04),
    11: (5.1259, 1.6899e-02, 1.0337e-02, -7.1811e-03, 1.0443e-03, 0.0, 0.0),
    12: (-0.26481, -2.0248e-02, -8.121e-04, 1.0733e-03, -1.1344e-04, 0.0, 0.0),
    13: (-5.3977, -3.955e-02, 1.4579e-02, -4.2134e-03, 6.1635e-04, 0.0, 0.0),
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
