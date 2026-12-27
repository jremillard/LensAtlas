"""US9638891B2/example-2: wide-angle lens, 11 elements, 4.109 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 4.109 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.74666, 2.853, (1.51633, 64.14)),  # 1
    (70.46242, 0.1, None),
    (16.07143, 1.0, (1.71299, 53.87)),
    (5.94874, 3.345, None),
    (-166.01716, 0.8, (1.72916, 54.68)),  # 5
    (7.06402, 1.892, None),
    (-42.82667, 4.458, (1.69591, 30.3)),
    (-23.9536, 0.1, None),
    (19.83341, 3.466, (1.77, 32.35)),
    (9.65748, 0.932, None),  # 10
    (12.65846, 4.005, (1.76867, 39.25)),
    (-29.88593, 2.871, None),
    (0.0, 2.093, None),  # 13: stop
    (-69.66553, 3.649, (1.78931, 46.97)),
    (-14.02684, 0.1, None),  # 15
    (30.18083, 2.602, (1.497, 81.54)),
    (-8.61514, 1.01, (1.87104, 24.01)),
    (-21.03579, 0.1, None),
    (14.0552, 1.117, (1.73206, 35)),
    (7.12848, 2.857, (1.618, 63.33)),  # 20
    (-249.4282, 5.0, None),
    (0.0, 0.9, (1.51633, 64.14)),
    (0.0, 2.426, None),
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
