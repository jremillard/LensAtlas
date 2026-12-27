"""US11009676B2/example-3: camera lens, 11 elements, 34.489 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 34.489 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (90.39228, 1.0, (1.6727, 32.1)),  # 1
    (27.11437, 15.722, None),
    (33.68542, 5.401, (1.8, 29.84)),
    (-232.99734, 2.194, None),
    (21.30913, 7.26, (1.618, 63.33)),  # 5
    (-34.56535, 0.8, (1.62004, 36.26)),
    (14.03959, 7.142, None),
    (0.0, 7.481, None),  # 8: stop
    (-13.83387, 0.8, (1.6398, 34.47)),
    (72.48789, 7.398, (1.618, 63.33)),  # 10
    (-21.80272, 0.2, None),
    (-264.07626, 3.762, (1.6516, 58.55)),
    (-37.16619, 0.2, None),
    (76.83307, 8.552, (1.6516, 58.55)),
    (-85.69829, 1.779, None),  # 15
    (267.06657, 7.01, (1.5168, 64.2)),
    (32.6251, 7.0, (1.618, 63.33)),
    (-41.27857, 3.364, None),
    (-32.59003, 1.0, (1.91082, 35.25)),
    (-426.72108, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.295, None),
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
