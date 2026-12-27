"""US10921558B2/table-5: miniature camera lens, 6 elements, 2.613 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.613 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.8, (1.525, 54.5)),  # 1
    (-194.0, 0.15, None),
    (0.0, 0.093, None),  # 3: stop
    (0.0, -0.093, None),
    (1.644, 0.475, (1.545, 56)),  # 5
    (14.907, 0.331, None),
    (-13.821, 0.308, (1.678, 19.5)),
    (8.973, 0.094, None),
    (-3.585, 0.683, (1.545, 56)),
    (-1.021, 0.132, None),  # 10
    (5.795, 0.351, (1.661, 20.4)),
    (2.521, 0.181, None),
    (1.019, 0.304, (1.545, 56)),
    (0.683, 0.463, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.267, None),
    (0.0, -0.038021, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    5: (0.0, -6.24275e-02, 2.23284e-01, -1.63066e+00, 4.40169e+00, -6.56826e+00, 3.40374e+00, 0.0, 0.0, 0.0),
    6: (0.0, -1.37057e-01, -4.23746e-01, 2.19635e+00, -9.80697e+00, 2.2444e+01, -2.68699e+01, 1.29431e+01, 0.0, 0.0),
    7: (0.0, -3.59915e-01, -4.39085e-01, 1.88564e+00, -7.83224e+00, 1.63691e+01, -1.39927e+01, 3.99334e+00, 0.0, 0.0),
    8: (0.0, -2.13554e-01, 5.07277e-01, -2.11887e+00, 2.76632e+00, -5.19544e-01, -1.0338e+00, 4.90923e-01, 0.0, 0.0),
    9: (0.0, -4.52048e-02, 1.51194e+00, -5.57055e+00, 8.74391e+00, -6.55745e+00, 2.18277e+00, -2.0009e-01, 0.0, 0.0),
    10: (-1.0, 3.64445e-01, -1.05724e+00, 1.83472e+00, -1.88816e+00, 1.14633e+00, -3.45145e-01, 4.118e-02, 0.0, 0.0),
    11: (0.0, 5.94928e-01, -1.70827e+00, 2.07367e+00, -1.04015e+00, -6.33299e-01, 1.34852e+00, -9.22652e-01, 3.08356e-01, -4.18203e-02),
    12: (-1.0, 5.18526e-01, -1.81221e+00, 2.73183e+00, -2.59519e+00, 1.61912e+00, -6.60214e-01, 1.69072e-01, -2.45783e-02, 1.53972e-03),
    13: (-1.0, -5.93494e-01, -2.54816e-01, 8.81176e-01, -7.33021e-01, 3.27849e-01, -8.82522e-02, 1.43255e-02, -1.29522e-03, 5.01917e-05),
    14: (-1.0, -1.03243e+00, 9.35381e-01, -6.39242e-01, 3.29479e-01, -1.20446e-01, 2.93661e-02, -4.48247e-03, 3.85358e-04, -1.42048e-05),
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
