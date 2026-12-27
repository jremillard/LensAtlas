"""US10295780B2/example-6: telephoto lens, 15 elements, 77.82 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 77.82 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (111.1836, 4.26, (1.6779, 55.34)),  # 1
    (-111.1836, 0.1, None),
    (39.2964, 4.1, (1.497, 81.54)),
    (375.8797, 0.88, None),
    (-158.1262, 1.1, (1.64769, 33.79)),  # 5
    (23.6588, 2.36, None),
    (25.763, 5.28, (1.6516, 58.55)),
    (-222.4108, 2.25, None),
    (-180.677, 0.92, (1.51742, 52.43)),
    (25.2874, 2.8, None),  # 10
    (-190.5452, 0.89, (1.83481, 42.72)),
    (24.9519, 3.43, (2.00069, 25.46)),
    (164.4824, 19.15, None),
    (0.0, 19.51, None),  # 14: stop
    (247.0679, 3.55, (1.43875, 94.94)),  # 15
    (-39.3025, 0.1, None),
    (37.7333, 6.06, (1.497, 81.54)),
    (-28.3997, 0.95, (1.72825, 28.46)),
    (-59.2317, 6.54, None),
    (-50.1768, 3.66, (1.92119, 23.96)),  # 20
    (-20.7585, 0.96, (1.6935, 53.2)),
    (26.1737, 3.84, None),
    (36.0889, 5.22, (1.72342, 37.95)),
    (-52.9615, 2.07, None),
    (-38.0654, 3.15, (1.883, 40.76)),  # 25
    (-21.2315, 1.01, (1.80809, 22.76)),
    (0.0, 26.54, None),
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
