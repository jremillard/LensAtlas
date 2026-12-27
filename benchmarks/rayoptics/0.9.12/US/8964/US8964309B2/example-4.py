"""US8964309B2/example-4: miniature camera lens, 5 elements, 3.16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.624, 0.44, (1.53463, 56.22)),
    (-10.854, 0.04, None),
    (-11.704, 0.29, (1.61417, 25.64)),
    (2.607, 0.14, None),  # 5
    (2.885, 0.33, (1.53463, 56.22)),
    (15.211, 0.51, None),
    (-3.594, 0.51, (1.53463, 56.22)),
    (-0.81, 0.26, None),
    (-4.467, 0.4, (1.53463, 56.22)),  # 10
    (0.947, 0.66, None),
    (0.0, 0.26, (1.51633, 64.14)),
    (0.0, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.49, 4.66035e-03, -6.85006e-02, 8.45794e-02, -2.59615e-01, 0.0, 0.0),
    3: (-961.078, -1.31653e-01, 3.12074e-01, -6.87966e-01, 3.70516e-01, 0.0, 0.0),
    4: (-216.427, -1.86145e-02, 4.12857e-01, -9.29786e-01, 7.42836e-01, 0.0, 0.0),
    5: (-37.611, 1.71995e-01, 1.77317e-02, -8.71275e-02, -6.7808e-02, 1.31241e-01, 0.0),
    6: (-45.023, 9.81686e-03, -1.42942e-01, 2.61722e-01, -9.32263e-02, 0.0, 0.0),
    7: (0.372, -9.02348e-02, 7.20877e-03, -1.39391e-01, 1.90676e-01, 0.0, 0.0),
    8: (-9.757, -1.69979e-02, 1.52627e-02, -4.65208e-04, -4.84153e-02, 2.17603e-02, 0.0),
    9: (-3.523, -6.36764e-02, 8.08352e-02, 2.37013e-02, -3.1895e-02, 5.84446e-03, 0.0),
    10: (-84.623, -9.09268e-02, 3.7217e-02, -2.20901e-03, -7.61442e-04, 2.06833e-05, 1.11766e-05),
    11: (-7.295, -7.01678e-02, 2.94371e-02, -7.66693e-03, 1.01067e-03, -5.13183e-05, -4.53051e-07),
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
