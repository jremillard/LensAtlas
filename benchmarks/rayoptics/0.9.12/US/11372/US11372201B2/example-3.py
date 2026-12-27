"""US11372201B2/example-3: eleven-element telephoto lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (133.448, 4.39, (1.59349, 67.0)),
    (245.324, 9.88, None),
    (54.814, 10.0, (1.43875, 94.7)),
    (-294.426, 8.61, None),
    (59.825, 5.12, (1.43875, 94.7)),
    (631.348, 1.04, None),
    (-254.244, 1.3, (1.741, 52.6)),
    (50.472, 73.9, None),
    (64.215, 1.81, (1.497, 81.5)),
    (103.624, 2.1, None),
    (0.0, 5.0, None),  # 11: stop
    (-63.723, 1.0, (1.91082, 35.3)),
    (87.812, 3.0, (1.738, 32.3)),
    (-56.968, 11.15, None),
    (115.364, 3.17, (1.738, 32.3)),
    (-37.33, 2.45, (1.497, 81.5)),
    (180.804, 0.79, None),
    (-66.872, 1.38, (1.91082, 35.3)),
    (79.176, 2.11, None),
    (-814.769, 1.89, (1.48749, 70.2)),
    (-67.269, 178.41, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=582 / 11.31)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=2.13, flds=[0.0, 2.13])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 11:
        sm.set_stop()
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "bf": fod.bfl}))
