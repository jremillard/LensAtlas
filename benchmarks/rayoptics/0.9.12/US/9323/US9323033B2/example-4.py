"""US9323033B2/example-4: camera lens, 19 elements, 1 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.1057, 0.52, (1.80518, 25.42)),  # 1
    (13.342, 2.48, (1.497, 81.54)),
    (-69.2272, 0.02, None),
    (21.1449, 0.96, (1.497, 81.54)),
    (176.8167, 0.02, None),  # 5
    (9.9756, 1.16, (1.804, 46.58)),
    (27.7387, 0.21, None),
    (14.0658, 0.19, (1.883, 40.76)),
    (1.8589, 1.04, None),
    (-6.2508, 0.17, (1.883, 40.76)),  # 10
    (8.0439, 0.02, None),
    (4.0726, 1.07, (1.84661, 23.78)),
    (-4.3605, 0.18, (1.83481, 42.73)),
    (46.813, 9.65, None),
    (0.0, 0.47, None),  # 15: stop
    (27.2981, 0.76, (1.58313, 59.46)),
    (-6.2869, 0.24, None),
    (-3.7675, 0.2, (1.83914, 43.98)),
    (4.1896, 0.96, (1.78572, 26.26)),
    (-9.7904, 0.73, None),  # 20
    (6.8331, 0.21, (1.84248, 36.63)),
    (4.05, 1.25, (1.48814, 57.22)),
    (-9.7759, 0.35, None),
    (-11.6303, 0.38, (1.83846, 44.14)),
    (-27.0751, 2.47, None),  # 25
    (10.521, 1.14, (1.49903, 63.24)),
    (-4.0856, 0.22, (1.84493, 22.76)),
    (-13.6321, 0.12, None),
    (10.1527, 1.11, (1.58313, 59.46)),
    (-5.1888, 0.35, None),  # 30
    (-5.6285, 0.23, (1.77906, 50.06)),
    (4.4628, 1.73, (1.70842, 45.48)),
    (-5.1446, 2.39, None),
    (0.0, 4.92, (1.70155, 41.1)),
    (0.0, 1.58, (1.51632, 64)),  # 35
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    16: (-15.611728, -3.2445984e-06, 4.7714244e-03, -1.0963357e-03, 1.3670893e-03, -3.0336404e-03, 4.056506e-03, -3.0641319e-03, 8.738373e-04, 3.7352663e-04, -1.8841039e-04, -2.4095616e-04, 2.4556456e-04, -8.6189949e-05, 1.1130998e-05),
    17: (-7.8181158, 1.5163942e-06, -3.0949107e-03, 1.7079119e-03, -2.9515927e-03, 3.9508117e-04, 2.4370121e-03, -3.0211878e-03, 2.6077863e-03, -2.376947e-03, 1.9871172e-03, -1.2593799e-03, 5.3746149e-04, -1.3420468e-04, 1.4617857e-05),
    29: (-5.1502973, -3.399132e-06, -5.2633508e-04, 1.5559759e-03, -1.0468673e-03, -3.232249e-04, 8.2698796e-04, -4.89069e-04, 1.3436386e-04, 6.5269175e-06, -3.6196693e-05, 2.5020038e-05, -8.9423153e-06, 1.666616e-06, -1.2882715e-07),
    30: (-2.2070132, -4.4430615e-08, 2.5917074e-04, -1.1242357e-04, 6.6731822e-06, -7.3032429e-06, 7.7995654e-06, -3.6643618e-06, 9.898459e-09, 1.0668768e-06, -6.268203e-07, 1.5627035e-07, -8.978797e-09, -3.4046142e-09, 5.2046659e-10),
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
