"""US10061102B2/example-1: camera lens, 9 elements, 34.976 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 34.976 / 1.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.98481, 6.942, (1.9165, 31.6)),  # 1
    (91.11936, 8.698, None),
    (39.43817, 4.091, (1.80809, 22.76)),
    (14.06533, 6.601, None),
    (0.0, 9.721, None),  # 5: stop
    (-10.99802, 0.75, (1.92286, 20.88)),
    (-61.01086, 1.444, None),
    (-61.03421, 5.881, (1.6516, 58.55)),
    (-14.95599, 4.207, None),
    (-183.93957, 3.545, (1.89286, 20.36)),  # 10
    (-31.19526, 9.4, None),
    (35.97706, 6.554, (1.51633, 64.14)),
    (-40.62468, 0.75, (1.80518, 25.42)),
    (-260.78743, 20.873, None),
    (31.59658, 0.75, (1.84666, 23.78)),  # 15
    (16.68808, 6.851, (1.497, 81.54)),
    (-164.97752, 4.1, None),
    (0.0, 1.431, (1.51633, 64.14)),
    (0.0, 9.656, None),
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
