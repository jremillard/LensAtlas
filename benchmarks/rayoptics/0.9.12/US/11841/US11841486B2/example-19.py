"""US11841486B2/example-19: camera lens, 16 elements, 32.017 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 32.017 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-158.58566, 2.0, (1.56926, 62.34)),  # 1
    (45.50663, 11.311, None),
    (-58.28419, 1.86, (1.82401, 23.8)),
    (41.90339, 13.828, (1.88018, 21.34)),
    (-101.8151, 0.1, None),  # 5
    (98.28394, 8.0, (1.99999, 15)),
    (-127.35841, 0.1, None),
    (-132.35649, 1.6, (1.85117, 22.44)),
    (84.30253, 1.535, None),
    (137.70215, 12.985, (1.66628, 58.19)),  # 10
    (-39.49589, 2.0, (1.86788, 21.61)),
    (-124.45426, 0.1, None),
    (73.44245, 7.449, (1.82042, 45.96)),
    (-358.81915, 0.0, None),
    (52.607, 4.584, (1.7106, 55.97)),  # 15
    (93.76319, 0.25, None),
    (35.01559, 11.718, (1.816, 46.62)),
    (-112.0249, 1.0, (1.83429, 23.29)),
    (45.38534, 0.919, None),
    (60.40304, 1.3, (1.80688, 24.66)),  # 20
    (21.37711, 7.0, None),
    (0.0, 10.229, None),  # 22: stop
    (-24.07079, 1.4, (1.48001, 58.75)),
    (352.80309, 0.1, None),
    (39.97798, 8.898, (1.94001, 31.43)),  # 25
    (-30.93442, 1.21, (1.76519, 26.74)),
    (59.03069, 1.0, None),
    (53.18296, 5.5, (1.8061, 40.73)),
    (-44.23856, 11.831, None),
    (0.0, 2.15, (1.54763, 54.98)),  # 30
    (0.0, 1.32, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    28: (0.0, -1.0078045e-05, -3.5300117e-08, -8.3277198e-10, 4.3699816e-11, -7.6172757e-13, 6.9072493e-15, -3.4626193e-17, 9.0691746e-20, -9.6047967e-23),
    29: (0.0, 8.829853e-06, -1.8081425e-07, 5.3397794e-09, -9.6079166e-11, 1.0902419e-12, -7.9169687e-15, 3.6005727e-17, -9.3635343e-20, 1.0660537e-22),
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
