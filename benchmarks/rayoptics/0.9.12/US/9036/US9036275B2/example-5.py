"""US9036275B2/example-5: miniature camera lens, 5 elements, 3.7 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.7 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.444, 0.6, (1.5447, 56.2)),
    (-33.128, 0.05, None),
    (1000.0, 0.27, (1.6347, 23.9)),
    (2.861, 0.35, None),  # 5
    (3.381, 0.32, (1.6347, 23.9)),
    (3.678, 0.43, None),
    (-8.888, 0.68, (1.5447, 56.2)),
    (-1.052, 0.25, None),
    (-1.55, 0.45, (1.5305, 55.7)),  # 10
    (2.261, 0.27, None),
    (0.0, 0.25, (1.5163, 64.1)),
    (0.0, 0.384521, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.2336, -5.8296e-03, -1.5568e-02, -5.3262e-02, 2.7031e-02, 1.58e-02, -1.3195e-01),
    3: (30.0, -1.8033e-02, -9.6272e-02, 4.0108e-02, -6.0566e-02, -6.6827e-02, 5.7149e-02),
    4: (-30.0, 2.7444e-02, 6.8808e-02, -1.2217e-01, 4.1291e-02, 1.0017e-01, -3.6176e-02),
    5: (-10.854, 9.3983e-02, 9.8346e-02, -9.4782e-03, -2.0367e-02, 1.3818e-02, 8.9429e-02),
    6: (-4.4397, -1.7471e-01, 4.424e-02, 3.9542e-03, -4.3578e-02, 7.2269e-02, -5.7181e-02),
    7: (-30.0, -6.702e-02, -3.8314e-02, 2.0066e-02, 1.7593e-02, 9.6421e-04, -4.8787e-03),
    8: (27.167, -1.7867e-02, 3.8188e-02, -3.8526e-02, -2.5044e-03, 1.1129e-02, -2.3688e-03),
    9: (-2.6802, 2.8685e-03, 5.6504e-02, -2.2208e-02, -9.705e-04, 1.4248e-03, -1.203e-04),
    10: (-5.5671, -5.4517e-02, 1.8813e-02, 3.6265e-04, -4.2331e-04, -7.0959e-06, 5.3942e-06),
    11: (-13.811, -6.4541e-02, 1.862e-02, -4.396e-03, 3.9423e-04, -1.2357e-05, 1.479e-06),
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
