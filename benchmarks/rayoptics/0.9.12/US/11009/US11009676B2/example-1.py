"""US11009676B2/example-1: camera lens, 11 elements, 25.766 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 25.766 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.49545, 1.0, (1.7725, 49.6)),  # 1
    (27.669, 21.482, None),
    (50.50962, 4.562, (1.83481, 42.72)),
    (-125.73063, 1.78, None),
    (21.16426, 9.795, (1.59522, 67.73)),  # 5
    (-28.9522, 0.81, (1.53172, 48.84)),
    (12.96142, 5.184, None),
    (0.0, 4.414, None),  # 8: stop
    (-13.49552, 0.8, (1.801, 34.97)),
    (79.02192, 6.237, (1.59522, 67.73)),  # 10
    (-20.16565, 0.2, None),
    (-212.8463, 3.504, (1.6516, 58.55)),
    (-33.02585, 0.2, None),
    (82.58302, 5.925, (1.6516, 58.55)),
    (-42.53843, 0.1, None),  # 15
    (22.68328, 5.49, (1.84666, 23.78)),
    (17.02745, 2.255, None),
    (53.2044, 7.0, (1.618, 63.33)),
    (-18.76501, 4.869, (1.61293, 37)),
    (2798710.75014, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.279, None),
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
