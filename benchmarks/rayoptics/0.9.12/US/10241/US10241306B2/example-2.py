"""US10241306B2/example-2: telephoto lens, 18 elements, 392.007 mm, f/4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 392.007 / 4.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.727, 10.5, (1.48749, 70.23)),  # 1
    (651.737, 15.541, None),
    (71.134, 16.724, (1.43875, 94.66)),
    (362.718, 26.42, None),
    (158.408, 3.2, (1.6968, 55.53)),  # 5
    (41.4, 14.5, (1.43875, 94.66)),
    (414.878, 1.116, None),
    (61.312, 11.5, (1.43875, 94.66)),
    (-114.766, 3.0, (1.7725, 49.6)),
    (72.164, 30.845, None),  # 10
    (89.837, 7.0, (1.60342, 38.03)),
    (-1077.583, 3.5, None),
    (0.0, 20.4, None),  # 13: stop
    (379.994, 2.1, (1.8081, 22.76)),
    (-187.856, 0.8, (1.713, 53.87)),  # 15
    (31.756, 27.948, None),
    (29.444, 1.0, (1.92119, 23.96)),
    (23.133, 5.053, (1.48749, 70.23)),
    (-127.088, 3.6, None),
    (188.909, 3.0, (1.85478, 24.8)),  # 20
    (-42.257, 0.9, (1.6968, 55.53)),
    (20.229, 4.624, None),
    (-30.088, 0.9, (1.6968, 55.53)),
    (172.684, 3.3, None),
    (45.787, 6.751, (1.62004, 36.26)),  # 25
    (-30.959, 2.5, (1.92286, 20.88)),
    (-45.012, 0.1, None),
    (64.53, 7.523, (1.61293, 37)),
    (-27.877, 2.5, (1.92286, 20.88)),
    (-70.103, 31.644899, None),  # 30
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
