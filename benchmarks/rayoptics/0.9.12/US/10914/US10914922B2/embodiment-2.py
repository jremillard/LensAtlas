"""US10914922B2/embodiment-2: miniature camera lens, 6 elements, 3.986 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.986 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.401, 0.35, (1.618, 63.4)),
    (8.148, 0.035, None),
    (2.381, 0.23, (1.6713, 19.24)),
    (1.916, 0.419, None),  # 5
    (-28.76, 0.23, (1.6713, 19.24)),
    (9.975, 0.05, None),
    (8.022, 0.631, (1.5352, 56.09)),
    (-5.546, 0.755, None),
    (-149.172, 0.501, (1.7292, 54.68)),  # 10
    (-2.584, 0.828, None),
    (-1.741, 0.3, (1.5352, 56.09)),
    (6.719, 0.163, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.084358, 2.1908e-02, -6.4758e-03, 2.2827e-02, 7.1056e-03, -1.8872e-02, 1.4158e-02, 0.0),
    3: (-150.0, 4.7857e-02, -1.3286e-02, 2.9717e-02, 2.5613e-02, -2.3548e-02, -4.2894e-02, 4.5061e-02),
    4: (0.8153, -7.084e-02, 2.2283e-02, 2.0588e-02, -1.86e-02, -1.7239e-02, 3.404e-03, 3.4951e-03),
    5: (0.0, -7.5161e-02, 6.1463e-03, 1.1653e-02, -9.1235e-03, -1.3919e-02, 1.3347e-03, 6.8039e-04),
    6: (0.0, -6.3868e-02, -2.4792e-02, 5.0794e-03, -8.3415e-03, -8.2229e-03, 8.6403e-04, 6.7131e-03),
    7: (58.197, -8.1955e-02, 2.3158e-02, 4.1166e-03, -1.2775e-02, 6.5132e-03, -7.0921e-04, 0.0),
    8: (4.0894, -7.6418e-02, 3.9397e-02, -3.5529e-03, -1.0688e-03, 6.4749e-04, -1.9402e-04, 1.1704e-04),
    9: (-16.832, -6.5499e-02, -4.2081e-03, -3.8288e-03, 4.2274e-03, -1.4773e-03, 4.9061e-05, 3.8801e-04),
    10: (0.0, -1.1271e-02, 3.9206e-03, -2.9235e-03, 2.0538e-04, 6.4766e-06, 1.2092e-05, -2.1653e-06),
    11: (-0.43563, 2.3086e-02, 6.5648e-03, -2.1121e-03, 2.3055e-04, -5.659e-06, -5.3689e-07, -7.7614e-09),
    12: (-3.3122, -3.1924e-02, 7.0738e-03, 9.4302e-05, -6.9298e-05, -5.8534e-06, 1.4023e-06, -5.608e-08),
    13: (3.4804, -2.8672e-02, 3.2162e-03, -2.4509e-04, 5.6793e-06, -4.6483e-06, 8.0714e-07, -4.2366e-08),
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
