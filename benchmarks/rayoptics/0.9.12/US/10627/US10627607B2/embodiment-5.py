"""US10627607B2/embodiment-5: miniature camera lens, 7 elements, 2.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.53 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.015, 1.476, (1.5441, 56.09)),  # 1
    (4.555, 2.736, None),
    (-6.273, 2.852, (1.6142, 25.59)),
    (-4.266, 0.158, None),
    (3.671, 1.336, (1.5441, 56.09)),  # 5
    (10.188, 0.34, None),
    (0.0, 0.028, None),  # 7: stop
    (5.437, 0.952, (1.5441, 56.09)),
    (-2.143, 0.049, None),
    (-1.829, 0.591, (1.65038, 21.52)),  # 10
    (-13.784, 0.23, None),
    (4.859, 1.07, (1.5311, 55.9)),
    (-4.922, 0.172, None),
    (7.296, 0.941, (1.5348, 55.71)),
    (1.751, 0.38, None),  # 15
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.505, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.0, 4.3203e-03, -2.9164e-04, 1.1208e-05, -2.9224e-07, 4.7773e-09),
    2: (-1.9238, 9.1734e-03, -3.5354e-04, -1.4839e-05, -1.591e-06, 1.8029e-07),
    3: (-0.2149, 4.5369e-04, 2.4874e-05, 7.217e-07, 2.0799e-08, -2.2134e-09),
    4: (-4.4268, 2.6659e-04, -5.9363e-05, 3.5119e-06, 6.3006e-08, 0.0),
    5: (-1.1217, -6.5306e-03, -1.4835e-03, -3.7511e-04, -4.7896e-05, 0.0),
    6: (0.0, -4.3693e-02, -1.3763e-03, 1.055e-03, 1.3809e-04, 0.0),
    8: (1.6894, -2.9104e-02, -2.2295e-02, 1.1713e-02, -4.5492e-02, 4.9519e-16),
    9: (1.8859, -4.8109e-02, -1.0648e-01, 4.3818e-02, 2.6793e-02, 4.9519e-16),
    10: (0.4072, -2.2725e-02, -8.0761e-02, 5.2006e-02, 2.473e-02, 4.9519e-16),
    11: (0.0, -4.2906e-02, 2.7461e-02, -3.0452e-03, 1.0184e-03, 0.0),
    12: (2.9904, -4.6039e-02, -8.4463e-03, -5.1335e-04, 3.9363e-05, 0.0),
    13: (-34.8764, 2.6022e-02, -2.046e-02, 3.3367e-03, -1.1112e-04, 0.0),
    14: (6.877, -7.8271e-02, 9.3639e-03, 5.9036e-04, -1.1851e-04, 0.0),
    15: (-7.0491, -2.6155e-02, 2.8461e-03, -1.9259e-04, 4.6563e-06, 0.0),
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
