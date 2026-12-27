"""US10295780B2/example-5: telephoto lens, 15 elements, 78.03 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 78.03 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (121.4288, 4.0, (1.804, 46.58)),  # 1
    (-121.4288, 0.1, None),
    (36.7569, 3.99, (1.53775, 74.7)),
    (193.3916, 1.19, None),
    (-159.9908, 1.1, (1.6727, 32.1)),  # 5
    (24.0649, 3.5, None),
    (26.6908, 5.33, (1.618, 63.33)),
    (-124.4782, 2.02, None),
    (-152.3447, 0.92, (1.51742, 52.43)),
    (24.1257, 2.92, None),  # 10
    (-124.7857, 0.89, (1.83481, 42.72)),
    (24.6072, 3.53, (2.00069, 25.46)),
    (228.5168, 17.66, None),
    (0.0, 19.75, None),  # 14: stop
    (1205.1409, 3.55, (1.43875, 94.94)),  # 15
    (-38.5291, 0.1, None),
    (39.963, 6.0, (1.497, 81.54)),
    (-28.4, 1.01, (1.74077, 27.79)),
    (-54.8549, 6.54, None),
    (-53.7791, 3.65, (1.92119, 23.96)),  # 20
    (-22.1703, 0.96, (1.6935, 53.2)),
    (28.2097, 3.84, None),
    (36.4763, 5.6, (1.72, 41.98)),
    (-59.9309, 2.5, None),
    (-39.3483, 3.15, (1.883, 40.76)),  # 25
    (-23.4945, 1.01, (1.80809, 22.76)),
    (-461.5772, 28.19, None),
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
