"""US7408719B2/example-3: telephoto lens, 11 elements, 152 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 152 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (205.554, 9.12, (1.48749, 70.23)),  # 1
    (-672.762, 0.2, None),
    (84.508, 10.53, (1.497, 81.54)),
    (367.236, 3.2, None),
    (-541.763, 4.46, (1.7847, 26.29)),  # 5
    (91.865, 6.62, None),
    (88.062, 11.7, (1.43875, 94.93)),
    (-235.972, 1.2, None),
    (71.162, 12.17, (1.78472, 25.68)),
    (-189.493, 3.97, (1.744, 44.78)),  # 10
    (62.734, 29.6899, None),
    (0.0, 1.5, None),  # 12: stop
    (35.645, 8.5, (1.6228, 57.05)),
    (664.086, 5.19, (1.71736, 29.52)),
    (29.582, 3.09, None),  # 15
    (52.802, 4.18, (1.80518, 25.42)),
    (140.386, 2.68, None),
    (0.0, 2.5, (1.60342, 38.03)),
    (37.142, 10.51, None),
    (95.572, 4.2, (1.788, 47.37)),  # 20
    (-653.223, 37.47, None),
    (0.0, 0.62, (1.51633, 64.14)),
    (0.0, 1.21, None),
    (0.0, 3.25, (1.54771, 62.84)),
    (0.0, 0.15, None),  # 25
    (0.0, 0.76, (1.5231, 54.49)),
    (0.0, 1.06, None),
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
