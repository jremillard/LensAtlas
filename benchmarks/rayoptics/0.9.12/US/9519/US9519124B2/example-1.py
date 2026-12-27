"""US9519124B2/example-1: camera lens, 18 elements, 293.993 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 293.993 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (241.758, 5.3, (1.48749, 70.23)),  # 1
    (-3746.87, 25.034, None),
    (65.0, 11.0, (1.48749, 70.23)),
    (529.987, 2.0, (1.7725, 49.6)),
    (213.282, 31.856, None),  # 5
    (68.733, 2.0, (1.8044, 39.59)),
    (38.014, 9.2, (1.43875, 94.93)),
    (307.127, 1.0, None),
    (43.349, 8.5, (1.43875, 94.93)),
    (-147.947, 2.0, (1.7725, 49.6)),  # 10
    (56.68, 10.8, None),
    (409.022, 3.3, (1.8, 29.84)),
    (-220.992, 10.5, None),
    (0.0, 7.808, None),  # 14: stop
    (396.841, 2.6, (1.834, 37.16)),  # 15
    (-49.446, 0.1, None),
    (-49.446, 0.9, (1.755, 52.32)),
    (29.894, 20.787, None),
    (24.865, 1.0, (1.84666, 23.78)),
    (20.648, 4.9, (1.53996, 59.46)),  # 20
    (137.167, 3.0, None),
    (68.026, 3.3, (1.84666, 23.78)),
    (-55.162, 0.1, None),
    (-55.162, 0.9, (1.7725, 49.6)),
    (21.512, 3.593, None),  # 25
    (-45.346, 0.8, (1.72916, 54.68)),
    (87.853, 3.3, None),
    (40.342, 5.5, (1.6398, 34.46)),
    (-67.272, 2.048, None),
    (43.416, 7.0, (1.53172, 48.84)),  # 30
    (-27.576, 1.5, (1.84666, 23.78)),
    (-220.717, 35.353203, None),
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
