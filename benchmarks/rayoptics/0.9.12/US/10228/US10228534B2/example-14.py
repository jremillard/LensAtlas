"""US10228534B2/example-14: telephoto lens, 17 elements, 778.7 mm, f/5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 778.7 / 5.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (168.552, 14.91, (1.5927, 35.3)),  # 1
    (853.592, 122.18, None),
    (148.612, 11.95, (1.43387, 95.1)),
    (-254.303, 0.15, None),
    (-257.48, 3.2, (1.85478, 24.8)),  # 5
    (141.53, 0.15, None),
    (127.364, 12.78, (1.43387, 95.1)),
    (-174.232, 0.15, None),
    (577.17, 3.41, (1.89286, 20.4)),
    (4707.875, 3.6, None),  # 10
    (-190.967, 3.0, (1.804, 46.6)),
    (1388.4, 88.7, None),
    (145.654, 7.22, (1.59551, 39.2)),
    (-226.906, 2.8, (1.6779, 55.3)),
    (984.208, 3.28, None),  # 15
    (0.0, 63.32, None),  # 16: stop
    (-414.599, 1.2, (1.76385, 48.5)),
    (29.784, 4.8, (1.54814, 45.8)),
    (-119.234, 2.0, None),
    (99.17, 3.22, (1.78472, 25.7)),  # 20
    (-62.702, 1.3, (1.76385, 48.5)),
    (48.094, 3.54, None),
    (-80.964, 1.3, (1.76385, 48.5)),
    (140.808, 1.27, None),
    (57.182, 13.3, (1.673, 38.1)),  # 25
    (-35.514, 1.3, (1.59522, 67.7)),
    (74.378, 17.6, None),
    (112.883, 7.02, (1.65412, 39.7)),
    (-43.326, 1.7, (1.89286, 20.4)),
    (-99.977, 84.94, None),  # 30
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
