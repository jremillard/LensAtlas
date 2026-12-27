"""US10620398B2/example-8: telephoto lens, 20 elements, 123.329 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 123.329 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (322.62989, 3.342, (1.6398, 34.47)),  # 1
    (-232.97033, 0.312, None),
    (181.56084, 2.984, (1.43875, 94.66)),
    (-5167.85812, 0.106, None),
    (85.38361, 3.76, (1.43875, 94.66)),  # 5
    (335.57765, 0.253, None),
    (100.76426, 4.08, (1.762, 40.1)),
    (-444.11595, 1.4, (2.001, 29.13)),
    (285.36259, 4.471, None),
    (-302.45984, 1.206, (1.51633, 64.14)),  # 10
    (47.51145, 28.674, None),
    (0.0, 2.0, None),  # 12: stop
    (4237.25725, 2.51, (1.497, 81.54)),
    (-113.27025, 0.8, (1.762, 40.1)),
    (-882.2603, 30.516, None),  # 15
    (38.6851, 3.992, (1.43875, 94.66)),
    (-325.16376, 0.1, None),
    (45.93988, 1.011, (1.7495, 35.33)),
    (21.19752, 5.149, (1.497, 81.54)),
    (-5376.62543, 2.2, None),  # 20
    (282.05963, 1.059, (1.84666, 23.78)),
    (30.29178, 1.601, None),
    (41.98925, 3.883, (1.6968, 55.53)),
    (-205.20952, 3.04, None),
    (358.55402, 0.96, (1.755, 52.32)),  # 25
    (16.9782, 2.826, (2.001, 29.13)),
    (25.00983, 3.2, None),
    (-85.0, 1.5, (1.62041, 60.29)),
    (165.0, 4.512, None),
    (-55.76745, 0.91, (1.59522, 67.73)),  # 30
    (58.04073, 4.5, (2.00069, 25.46)),
    (-59.72944, 2.072, None),
    (37.74873, 6.5, (1.6968, 55.53)),
    (-61.19939, 4.0, None),
    (-50.50293, 1.25, (2.001, 29.13)),  # 35
    (422.78645, 29.048, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
