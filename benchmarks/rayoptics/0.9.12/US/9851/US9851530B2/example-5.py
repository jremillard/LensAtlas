"""US9851530B2/example-5: camera lens, 12 elements, 35.377 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35.377 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (249.62824, 2.785, (1.72916, 54.68)),  # 1
    (-100.1462, 0.1, None),
    (25.2017, 1.292, (1.80518, 25.42)),
    (16.99554, 1.966, None),
    (18.06882, 4.829, (1.89286, 20.36)),  # 5
    (21.7783, 4.602, None),
    (0.0, 2.798, None),  # 7: stop
    (-45.26465, 1.0, (1.84666, 23.78)),
    (44.98842, 3.914, None),
    (-13.58404, 3.441, (1.84666, 23.78)),  # 10
    (577.09873, 5.179, (1.755, 52.32)),
    (-20.54517, 0.1, None),
    (1468.47875, 3.773, (2.00272, 19.32)),
    (-39.51329, 12.762, None),
    (33.48091, 6.492, (1.497, 81.61)),  # 15
    (-51.4725, 1.32, (1.9165, 31.6)),
    (-139.5426, 16.204, None),
    (38.55227, 4.214, (1.9165, 31.6)),
    (17.62355, 4.276, (1.497, 81.54)),
    (-6211.85194, 2.0, None),  # 20
    (43.47944, 3.0, (1.51633, 64.14)),
    (180.00952, 2.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 16.96, None),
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
