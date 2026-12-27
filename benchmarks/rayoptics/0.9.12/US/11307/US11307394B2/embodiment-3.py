"""US11307394B2/embodiment-3: telephoto lens, 13 elements, 392.56 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 392.56 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (228.353, 17.18, (1.53172, 48.8)),  # 1
    (-690.036, 75.0, None),
    (132.954, 18.75, (1.43387, 95.1)),
    (-198.648, 0.41, None),
    (-194.953, 4.3, (1.738, 32.3)),  # 5
    (159.944, 0.4, None),
    (76.884, 14.26, (1.43387, 95.1)),
    (395.372, 18.31, None),
    (54.395, 5.42, (1.92286, 18.9)),
    (72.984, 3.0, (1.85478, 24.8)),  # 10
    (42.257, 13.64, None),
    (0.0, 49.72, None),  # 12: stop
    (69.803, 4.76, (1.59522, 67.7)),
    (629.692, 2.0, None),
    (84.829, 3.8, (1.84666, 23.8)),  # 15
    (-99.602, 1.71, (1.834, 37.2)),
    (39.209, 3.21, None),
    (-125.839, 1.63, (1.883, 40.8)),
    (85.402, 52.89, None),
    (196.775, 5.98, (1.6134, 44.3)),  # 20
    (-232.744, 0.2, None),
    (108.072, 12.43, (1.6134, 44.3)),
    (-78.068, 2.2, (1.8081, 22.8)),
    (-157.126, 59.99, None),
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
