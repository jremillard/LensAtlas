"""US8405915B2/example-4: camera lens, 20 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (126.2852, 3.3, (1.79952, 42.3)),  # 1
    (79.626, 10.6, (1.49782, 82.5)),
    (-541.0387, 0.1, None),
    (94.046, 3.7, (1.49782, 82.5)),
    (141.4849, 11.6537, None),  # 5
    (84.8758, 3.0, (1.84666, 23.8)),
    (57.932, 10.0, (1.58913, 61.2)),
    (885.9292, 2.0226, None),
    (862.8124, 2.0, (1.795, 45.3)),
    (48.1688, 4.0, None),  # 10
    (-176.6867, 2.0, (1.741, 52.7)),
    (34.0469, 6.7, (1.84666, 23.8)),
    (-305.808, 4.2, None),
    (-74.2246, 2.0, (1.816, 46.6)),
    (181.5933, 51.8351, None),  # 15
    (111.3175, 3.9, (1.62299, 58.2)),
    (-203.7316, 0.1, None),
    (52.5848, 7.0, (1.48749, 70.5)),
    (-64.132, 2.0, (1.7552, 27.5)),
    (289.7602, 0.5, None),  # 20
    (54.1239, 4.8, (1.48749, 70.5)),
    (-195.6914, 2.4769, None),
    (-89.0244, 1.8, (1.60311, 60.7)),
    (24.8548, 3.0, (1.70154, 41.2)),
    (45.6872, 7.6, None),  # 25
    (0.0, 16.2448, None),  # 26: stop
    (64.6827, 3.5, (1.48749, 70.5)),
    (-104.5194, 0.1, None),
    (51.5479, 1.5, (1.834, 37.2)),
    (32.0407, 4.7, (1.48749, 70.5)),  # 30
    (-120.2933, 21.1668, None),
    (-35.115, 1.5, (1.804, 46.6)),
    (45.0203, 4.0, (1.72825, 28.5)),
    (-135.5442, 54.999732, None),
]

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
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
