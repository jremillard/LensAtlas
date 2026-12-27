"""US10620398B2/example-5: telephoto lens, 15 elements, 123.279 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 123.279 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (238.12593, 3.153, (1.48749, 70.24)),  # 1
    (-1054.24176, 0.312, None),
    (356.37465, 3.886, (1.43875, 94.66)),
    (-323.08873, 0.408, None),
    (118.15055, 4.135, (1.43875, 94.66)),  # 5
    (382.03666, 0.5, None),
    (68.69085, 6.928, (1.673, 38.15)),
    (-209.01258, 2.311, (1.804, 46.58)),
    (151.61639, 4.942, None),
    (790.87527, 1.799, (1.51742, 52.43)),  # 10
    (44.29003, 55.3, None),
    (47.79939, 4.016, (1.43875, 94.66)),
    (-269.20482, 0.1, None),
    (38.6128, 1.21, (1.76182, 26.52)),
    (23.45793, 5.014, (1.497, 81.54)),  # 15
    (1219.13484, 4.1, None),
    (0.0, 1.7, None),  # 17: stop
    (482.95618, 1.0, (1.85442, 25.28)),
    (33.902, 1.257, None),
    (82.80932, 2.365, (1.883, 40.76)),  # 20
    (-169.24757, 3.0, None),
    (-268.78374, 1.11, (1.673, 38.15)),
    (16.11218, 2.8, (2.001, 29.13)),
    (21.88858, 3.5, None),
    (-73.20078, 1.52, (1.62041, 60.29)),  # 25
    (-614.77438, 6.039, None),
    (57.16994, 4.21, (1.85553, 23.52)),
    (-82.25431, 38.529, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 30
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
