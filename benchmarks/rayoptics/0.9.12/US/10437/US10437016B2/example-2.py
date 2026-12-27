"""US10437016B2/example-2: camera lens, 9 elements, 16.46 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.46 / 1.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.53196, 3.0, (1.85896, 22.73)),  # 1
    (12.76478, 3.017, None),
    (0.0, 2.2, (1.5168, 64.2)),
    (12.59175, 4.938, None),
    (24.28282, 4.5, (1.804, 46.58)),  # 5
    (-14.12611, 1.731, (1.51742, 52.43)),
    (-190.31176, 8.5, None),
    (0.0, 1.407, None),  # 8: stop
    (10.71771, 3.7, (1.8042, 46.5)),
    (27.18793, 0.9, None),  # 10
    (0.0, 1.0, (1.72825, 28.32)),
    (9.41592, 1.8, None),
    (62.9512, 5.21, (1.59522, 67.73)),
    (-8.1, 1.9, (2.00069, 25.46)),
    (-13.8628, 0.1, None),  # 15
    (26.24165, 2.8, (1.8515, 40.78)),
    (171.47944, 13.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.05, None),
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
