"""US12517332B2/example-1: wide-angle lens, 18 elements, -5.2 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = -5.2 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.827, 1.2, (2.00069, 25.5)),  # 1
    (6.712, 4.39, None),
    (18.337, 1.0, (1.8081, 22.8)),
    (7.051, 4.66, None),
    (-7.891, 1.0, (1.59522, 67.7)),  # 5
    (13.103, 1.2, None),
    (32.327, 3.48, (2.001, 29.1)),
    (-15.953, 0.2, None),
    (0.0, 12.0, (1.883, 40.8)),
    (0.0, 0.5, None),  # 10
    (0.0, 0.5, None),  # 11: stop
    (40.114, 1.0, (1.738, 32.3)),
    (13.261, 3.75, (1.59522, 67.7)),
    (-13.765, 12.54, None),
    (10.566, 6.92, (1.59522, 67.7)),  # 15
    (-21.744, 0.34, None),
    (-19.126, 1.2, (1.85478, 24.8)),
    (9.629, 1.24, None),
    (18.202, 6.18, (2.001, 29.1)),
    (-18.793, 1.34, None),  # 20
    (-9.726, 0.8, (1.738, 32.3)),
    (-26.088, 0.96, None),
    (43.841, 8.66, (1.72916, 54.7)),
    (-20.507, 23.06, None),
    (-206.735, 3.67, (2.00069, 25.5)),  # 25
    (-32.407, 2.23, None),
    (18.439, 4.18, (1.43875, 94.7)),
    (-19.222, 1.0, (1.66565, 35.6)),
    (-1197.331, 11.87, None),
    (95.703, 1.0, (2.001, 29.1)),  # 30
    (14.354, 3.65, (1.43875, 94.7)),
    (-26.746, 0.2, None),
    (27.807, 2.67, (1.48749, 70.2)),
    (-292.388, 0.2, None),
    (19.161, 3.72, (1.48749, 70.2)),  # 35
    (63.905, 28.4, None),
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
