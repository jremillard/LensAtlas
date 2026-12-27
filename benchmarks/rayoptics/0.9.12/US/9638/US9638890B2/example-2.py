"""US9638890B2/example-2: wide-angle lens, 11 elements, 4.098 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 4.098 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.95221, 3.26, (1.51633, 64.14)),  # 1
    (48.44357, 0.1, None),
    (14.66909, 1.0, (1.71299, 53.87)),
    (6.31383, 3.005, None),
    (32.14966, 0.8, (1.71299, 53.87)),  # 5
    (5.98668, 2.559, None),
    (-17.64405, 5.0, (1.8, 25)),
    (-20.49538, 0.1, None),
    (18.73879, 1.387, (1.8, 26.36)),
    (8.85934, 0.449, None),  # 10
    (11.36478, 4.5, (1.79999, 29.9)),
    (-56.36876, 3.324, None),
    (0.0, 2.08, None),  # 13: stop
    (-42.91383, 4.204, (1.74734, 53.27)),
    (-12.08141, 0.1, None),  # 15
    (29.86304, 2.702, (1.618, 63.33)),
    (-8.45189, 0.837, (1.9, 25.62)),
    (-29.05389, 0.1, None),
    (13.25979, 0.81, (1.50736, 53.64)),
    (6.37036, 3.036, (1.497, 81.54)),  # 20
    (-64.28962, 5.0, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 2.694, None),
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
