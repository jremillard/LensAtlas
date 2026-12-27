"""US12742949B2/example-2: telephoto lens, 20 elements, 504.99 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 504.99 / 5.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (140.7884, 9.2799, (1.497, 81.61)),  # 1
    (-2983.6838, 1.3052, None),
    (80.673, 10.2729, (1.437, 95.1)),
    (267.2084, 3.7, None),
    (88.2176, 2.5, (1.7725, 49.63)),  # 5
    (58.6143, 3.0731, None),
    (61.1979, 9.64, (1.437, 95.1)),
    (174.3498, 18.5785, None),
    (-346.0581, 2.0, (1.7725, 49.63)),
    (96.0936, 3.516, None),  # 10
    (75.0504, 9.2576, (1.437, 95.1)),
    (-256.0553, 30.4691, None),
    (179.2783, 1.5, (1.7725, 49.63)),
    (33.6244, 7.0233, (1.56732, 42.84)),
    (1876.25, 4.9136, None),  # 15
    (91.4634, 2.6101, (1.6727, 32.17)),
    (430.5662, 1.5, (1.7725, 49.63)),
    (52.4328, 29.7949, None),
    (0.0, 8.9386, None),  # 19: stop
    (47.24, 3.5406, (1.64769, 33.84)),  # 20
    (-53.37, 1.0, (1.5941, 60.47)),
    (36.8596, 2.7076, None),
    (-470.0733, 0.9, (1.883, 40.81)),
    (52.006, 5.531, None),
    (30.1323, 4.7326, (1.69895, 30.05)),  # 25
    (-167.2045, 4.5845, None),
    (-137.6655, 1.0, (1.92286, 20.88)),
    (20.9954, 4.5531, (1.72047, 34.71)),
    (95.3035, 5.399, None),
    (49.7673, 7.9623, (1.77047, 29.74)),  # 30
    (-24.7722, 1.0, (1.881, 40.14)),
    (33.7336, 5.5745, (1.77047, 29.74)),
    (-101.9666, 2.4752, None),
    (-41.3845, 1.0, (1.91082, 35.25)),
    (-88.8866, 50.110232, None),  # 35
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
