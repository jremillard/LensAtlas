"""US8405915B2/example-12: camera lens, 21 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (125.5034, 3.1, (1.79952, 42.3)),  # 1
    (76.9564, 8.2, (1.49782, 82.6)),
    (597.3071, 0.1, None),
    (92.8195, 7.5, (1.49782, 82.6)),
    (5664.2677, 14.2414, None),  # 5
    (83.4732, 2.8, (1.84666, 23.8)),
    (61.8777, 7.5, (1.58913, 61.2)),
    (222.6063, 2.2446, None),
    (218.694, 1.9, (1.816, 46.6)),
    (42.0813, 4.0, None),  # 10
    (-188.5623, 1.9, (1.755, 52.3)),
    (33.7734, 6.4, (1.80809, 22.8)),
    (1721.3104, 2.9, None),
    (-63.5455, 1.9, (1.816, 46.6)),
    (188.3593, 47.8881, None),  # 15
    (193.5184, 5.0, (1.6968, 55.5)),
    (-79.5259, 0.2, None),
    (67.1328, 7.3, (1.603, 65.5)),
    (-66.5546, 2.3, (1.84666, 23.8)),
    (-315.3675, 0.1, None),  # 20
    (74.7539, 2.9, (1.58913, 61.2)),
    (129.8989, 4.1814, None),
    (312.5475, 2.5, (1.7552, 27.5)),
    (69.6022, 3.3, None),
    (-86.8084, 2.3, (1.744, 44.8)),  # 25
    (39.3145, 3.3, (1.84666, 23.8)),
    (-38124.251, 4.1, None),
    (0.0, 28.3974, None),  # 28: stop
    (25.1712, 4.2, (1.48749, 70.5)),
    (87.3944, 5.4, None),  # 30
    (66.9683, 1.6, (1.7552, 27.5)),
    (18.6535, 6.7, (1.48749, 70.5)),
    (-69.4145, 11.3, None),
    (-23.7461, 1.4, (1.795, 45.3)),
    (27.0073, 6.1, (1.7552, 27.5)),  # 35
    (-40.9113, 54.914014, None),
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
