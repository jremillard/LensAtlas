"""US10620398B2/example-2: telephoto lens, 18 elements, 121.123 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 121.123 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (326.04159, 3.641, (1.6398, 34.47)),  # 1
    (-271.96452, 0.37, None),
    (174.68802, 3.749, (1.43875, 94.66)),
    (-6330.50491, 0.257, None),
    (80.09024, 3.939, (1.43875, 94.66)),  # 5
    (369.03242, 0.1, None),
    (95.4543, 4.207, (1.762, 40.1)),
    (-413.88937, 1.4, (2.001, 29.13)),
    (295.92216, 4.443, None),
    (-301.782, 1.2, (1.51823, 58.9)),  # 10
    (42.37215, 25.149, None),
    (0.0, 32.457, None),  # 12: stop
    (37.62668, 4.173, (1.43875, 94.66)),
    (-301.69293, 0.298, None),
    (59.48099, 1.164, (1.7495, 35.33)),  # 15
    (21.96065, 4.969, (1.53775, 74.7)),
    (21857.03559, 2.2, None),
    (341.75347, 1.0, (1.84666, 23.78)),
    (30.37451, 1.921, None),
    (41.51001, 3.48, (1.6968, 55.53)),  # 20
    (-169.24513, 3.01, None),
    (261.87777, 0.96, (1.755, 52.32)),
    (17.41166, 2.8, (2.001, 29.13)),
    (25.26317, 3.2, None),
    (-85.0, 1.5, (1.62041, 60.29)),  # 25
    (165.0, 4.815, None),
    (-57.97555, 0.998, (1.59522, 67.73)),
    (65.71377, 4.5, (2.00069, 25.46)),
    (-60.11371, 2.939, None),
    (38.31662, 6.5, (1.6968, 55.53)),  # 30
    (-58.90163, 4.0, None),
    (-51.02725, 1.25, (2.001, 29.13)),
    (350.0, 28.7, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 35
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
