"""US8896931B2/embodiment-1: miniature camera lens, 7 elements, 6.7 mm, f/3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 6.7 / 3.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-219.982, 0.8, (1.635, 23.868)),  # 1
    (37.795, 1.261, None),
    (19.107, 4.963, (1.531, 55.907)),
    (-26.558, 0.938, None),
    (-11.325, 0.7, (1.531, 55.907)),  # 5
    (5.38, 2.029, None),
    (7.678, 1.554, (1.635, 23.868)),
    (12.601, 16.49, None),
    (9.267, 0.952, (1.531, 55.907)),
    (18.326, 1.0, None),  # 10
    (0.0, 5.603, None),  # 11: stop
    (7.099, 3.3, (1.497, 81.558)),
    (-12.474, 0.801, None),
    (11.525, 0.55, (1.635, 23.868)),
    (5.469, 8.35, None),  # 15
    (0.0, 0.38, (1.552, 63.423)),
    (0.0, 1.84, None),
    (0.0, 0.5, (1.517, 64.197)),
    (0.0, 0.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.44e-05, 5.013e-07, -2.225e-09, 0.0),
    2: (0.0, 2.044e-06, 5.85e-08, 1.151e-09, 0.0),
    3: (0.0, 2.979e-05, -6.969e-07, 1.838e-09, 0.0),
    4: (0.0, 6.923e-05, -5.377e-07, 5.925e-10, 0.0),
    5: (0.0, 5.618e-04, -1.519e-06, 0.0, 0.0),
    6: (0.0, -7.828e-04, 3.872e-05, -1.26e-06, 3.542e-08),
    7: (0.0, -1.555e-04, 3.11e-05, -3.74e-07, 0.0),
    8: (0.0, 1.326e-04, 2.375e-05, -7.142e-07, 0.0),
    9: (0.0, -4.383e-05, -6.224e-06, 8.5e-07, -1.011e-07),
    10: (0.0, 7.456e-05, 3.269e-06, 0.0, 0.0),
    12: (0.0, -6.613e-04, -2.338e-05, -4.589e-07, 7.087e-08),
    13: (0.0, -1.079e-03, 3.018e-05, 0.0, 0.0),
    14: (0.0, -1.24e-03, 2.902e-05, 6.1e-07, 0.0),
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
