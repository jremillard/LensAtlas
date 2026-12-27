"""US12742949B2/example-1: 20-element 485 mm f/5.8 telephoto. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, glass
    (128.6213, 8.5472, (1.497, 81.61)),
    (1855.0184, 0.2257, None),
    (82.1712, 9.8467, (1.437, 95.1)),
    (291.1918, 3.7, None),
    (86.2308, 2.5, (1.7725, 49.63)),
    (57.9504, 3.3543, None),
    (61.4411, 9.64, (1.437, 95.1)),
    (197.3978, 18.5622, None),
    (-333.8043, 2.0, (1.7725, 49.63)),
    (93.3984, 0.3617, None),
    (73.6505, 9.0058, (1.437, 95.1)),
    (-256.0975, 29.8177, None),
    (126.7983, 1.5, (1.7725, 49.63)),
    (32.4202, 6.7928, (1.56732, 42.84)),
    (614.677, 5.1467, None),
    (91.765, 2.6326, (1.6727, 32.17)),
    (5455.7778, 1.5, (1.7725, 49.63)),
    (49.7976, 28.9503, None),
    (0.0, 14.3265, None),  # 19, stop
    (115.6881, 3.1058, (1.6727, 32.17)),
    (-37.9788, 1.0, (1.59282, 68.62)),
    (70.0614, 2.1219, None),
    (-243.6318, 0.9, (1.883, 40.81)),
    (47.2089, 5.8618, None),
    (28.0943, 5.4009, (1.6896, 31.14)),
    (-1449.5194, 5.0141, None),
    (-357.0678, 1.0, (1.94594, 17.98)),
    (21.1709, 5.9068, (1.69895, 30.05)),
    (149.0456, 2.9324, None),
    (41.7292, 10.1981, (1.7552, 27.53)),
    (-22.5524, 1.0, (1.883, 40.81)),
    (31.9918, 7.5209, (1.77047, 29.74)),
    (-92.9755, 3.7907, None),
    (-34.1613, 1.0, (1.90043, 37.37)),
    (-86.9114, 37.168151, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=485.0 / 5.8)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=2.53, flds=[0.0, 2.53])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 19:
        sm.set_stop()
opm.update_model()
fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "bf": fod.bfl}))
