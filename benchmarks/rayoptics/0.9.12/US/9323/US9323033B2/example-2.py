"""US9323033B2/example-2: camera lens, 19 elements, 1 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.8439, 0.52, (1.80518, 25.42)),  # 1
    (13.9638, 2.4, (1.497, 81.54)),
    (-61.9007, 0.02, None),
    (23.1316, 1.01, (1.497, 81.54)),
    (238.1287, 0.02, None),  # 5
    (10.1021, 1.1, (1.804, 46.58)),
    (27.3592, 0.21, None),
    (14.2796, 0.19, (1.883, 40.76)),
    (1.8911, 1.02, None),
    (-7.1447, 0.17, (1.883, 40.76)),  # 10
    (6.8241, 0.02, None),
    (3.8768, 0.98, (1.84661, 23.78)),
    (-5.2151, 0.18, (1.83481, 42.73)),
    (126.2615, 10.09, None),
    (0.0, 0.47, None),  # 15: stop
    (38.2624, 0.77, (1.58313, 59.46)),
    (-6.1929, 0.21, None),
    (-3.6458, 0.2, (1.84501, 43.5)),
    (4.0435, 1.1, (1.81507, 24.25)),
    (-9.6464, 0.67, None),  # 20
    (6.9272, 0.21, (1.83953, 28.21)),
    (4.0731, 1.19, (1.48749, 57.35)),
    (-9.2373, 0.35, None),
    (-9.8597, 0.38, (1.82803, 45.2)),
    (-35.8381, 2.1, None),  # 25
    (9.2622, 1.2, (1.51995, 63.32)),
    (-4.1315, 0.22, (1.845, 22.75)),
    (-13.7909, 0.12, None),
    (10.6566, 1.23, (1.58313, 59.46)),
    (-5.1097, 0.36, None),  # 30
    (-5.642, 0.23, (1.77929, 50.07)),
    (4.3801, 1.75, (1.70843, 45.51)),
    (-5.1076, 2.39, None),
    (0.0, 4.92, (1.70155, 41.1)),
    (0.0, 1.58, (1.51632, 64)),  # 35
    (0.0, 0.01, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    16: (-15.676615, -5.2503283e-07, 6.154233e-03, -8.0261417e-04, 2.2116537e-04, -4.8862624e-04, 5.2682716e-04, -7.5122916e-05, -5.1876742e-04, 6.5066864e-04, -3.1267727e-04, -4.6003609e-06, 7.2993883e-05, -3.0667549e-05, 4.2741351e-06),
    17: (-7.8500601, -2.6469422e-06, -1.7630703e-03, 1.6068166e-03, -2.732193e-03, -6.2340824e-04, 3.7675774e-03, -3.0053018e-03, 8.1473667e-04, -6.9008165e-05, 3.7617472e-04, -5.5552025e-04, 3.5033607e-04, -1.0791384e-04, 1.33169e-05),
    29: (-5.1096673, -1.3586751e-06, -6.2285514e-04, 1.688619e-03, -1.2765292e-03, -4.4168116e-05, 5.0714647e-04, -1.9029311e-04, -3.4802139e-05, 2.9391313e-05, 5.4835971e-06, -9.385176e-06, 3.7730191e-06, -7.4364433e-07, 6.0829704e-08),
    30: (-2.2464168, -4.2777417e-08, 4.2553668e-04, -1.1361229e-04, 7.0181691e-06, -6.6585644e-06, 7.5228212e-06, -3.4834405e-06, 3.9843175e-07, 2.3075048e-07, 1.167348e-07, -2.2052445e-07, 1.0432887e-07, -2.2316108e-08, 1.8752975e-09),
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
