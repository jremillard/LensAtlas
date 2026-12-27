"""US10620398B2/example-1: telephoto lens, 18 elements, 121.605 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 121.605 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (281.39013, 3.699, (1.6398, 34.47)),  # 1
    (-223.90827, 0.499, None),
    (183.55525, 3.339, (1.43875, 94.66)),
    (39238.31894, 0.5, None),
    (83.59344, 3.977, (1.43875, 94.66)),  # 5
    (329.20687, 0.39, None),
    (100.15706, 4.104, (1.762, 40.1)),
    (-368.92131, 1.4, (2.001, 29.13)),
    (214.82414, 4.801, None),
    (-267.61392, 1.2, (1.51633, 64.14)),  # 10
    (48.04242, 29.079, None),
    (0.0, 31.171, None),  # 12: stop
    (36.93082, 4.117, (1.43875, 94.66)),
    (-369.72388, 0.1, None),
    (47.17491, 1.01, (1.7495, 35.33)),  # 15
    (21.18111, 5.224, (1.497, 81.54)),
    (-6673.28679, 2.2, None),
    (426.59368, 1.0, (1.84666, 23.78)),
    (30.19824, 1.872, None),
    (40.62933, 4.226, (1.6968, 55.53)),  # 20
    (-207.68117, 3.0, None),
    (301.89318, 0.96, (1.755, 52.32)),
    (17.15529, 2.8, (2.001, 29.13)),
    (25.31483, 3.2, None),
    (-85.0, 1.5, (1.62041, 60.29)),  # 25
    (165.0, 4.509, None),
    (-57.80896, 1.51, (1.59522, 67.73)),
    (63.61394, 4.5, (2.00069, 25.46)),
    (-60.96139, 2.645, None),
    (38.05641, 6.5, (1.6968, 55.53)),  # 30
    (-60.17807, 4.0, None),
    (-50.62152, 1.25, (2.001, 29.13)),
    (422.78645, 28.68, None),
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
