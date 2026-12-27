"""US9164261B2/example-2: camera lens, 14 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.622146, 0.403, (1.51633, 64.14)),  # 1
    (25.029559, 0.0084, None),
    (2.630475, 0.1019, (1.85026, 32.27)),
    (1.233731, 0.3431, None),
    (3.194344, 0.0805, (1.84666, 23.78)),  # 5
    (1.326958, 0.3979, None),
    (-3.93882, 0.0795, (1.62041, 60.29)),
    (2.318824, 0.191, None),
    (3.459006, 1.5999, (1.68893, 31.07)),
    (-3.564142, 0.0057, None),  # 10
    (2.89562, 1.0725, (1.51633, 64.14)),
    (166.167256, 0.1866, None),
    (0.0, 0.2682, None),  # 13: stop
    (-1.317196, 0.0881, (1.804, 46.57)),
    (1.958414, 0.3748, (1.62004, 36.26)),  # 15
    (-1.621444, 0.0107, None),
    (2.272425, 0.3561, (1.497, 81.54)),
    (-2.082538, 0.2427, None),
    (1.460255, 0.3969, (1.497, 81.54)),
    (-1.953801, 0.0563, (1.834, 37.16)),  # 20
    (-7.637814, 0.1178, None),
    (2.109841, 0.0634, (1.80518, 25.42)),
    (0.987146, 0.1874, None),
    (1.656203, 0.5556, (1.58913, 61.14)),
    (-1.120389, 0.0633, (1.8044, 39.59)),  # 25
    (30.296732, 0.2682, None),
    (0.0, 0.1234, (1.51633, 64.14)),
    (0.0, 0.9933, None),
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
print(json.dumps(out))
