"""US11042013B2/example-2: telephoto lens, 9 elements, 34.4 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 303.0
STOP = 7
EPD = 34.4 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-550.0, 3.0, (1.8061, 33.27)),  # 1
    (-57.17, 0.7, None),
    (39.84, 9.5, (1.804, 46.58)),
    (78.19, 3.89, None),
    (-30.36, 4.5, (1.59551, 39.24)),  # 5
    (28.09, 1.39, None),
    (0.0, 2.95, None),  # 7: stop
    (-28.09, 4.5, (1.59551, 39.24)),
    (30.36, 2.17, None),
    (29.06, 4.76, (1.6516, 58.55)),  # 10
    (-29.71, 2.02, None),
    (29.06, 4.76, (1.6516, 58.55)),
    (-29.71, 1.79, None),
    (-20.2, 1.65, (1.5927, 35.31)),
    (20.2, 4.0, None),  # 15
    (38.51, 8.4, (1.603, 65.44)),
    (-38.51, 0.7, None),
    (57.17, 3.0, (1.8061, 33.27)),
    (555.0, 1.73, None),
    (0.0, 20.0, (1.58913, 61.14)),  # 20
    (0.0, 6.0, None),
    (0.0, 1.1, (1.51823, 58.9)),
    (0.0, 3.95, None),
    (0.0, 0.031491, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
