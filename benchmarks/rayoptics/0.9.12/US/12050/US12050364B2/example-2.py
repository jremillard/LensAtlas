"""US12050364B2/example-2: wide-angle lens, 10 elements, 3.2 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.2 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.234, 1.9, (2.001, 29.1)),  # 1
    (12.083, 14.92, None),
    (-52.303, 1.05, (2.001, 29.1)),
    (15.958, 3.39, None),
    (-20.211, 0.85, (1.95375, 32.3)),  # 5
    (430.947, 2.92, None),
    (251.947, 3.9, (1.76182, 26.5)),
    (-15.877, 11.47, None),
    (0.0, 11.69, (1.51633, 64.1)),
    (0.0, 4.58, None),  # 10
    (0.0, 2.95, None),  # 11: stop
    (48.345, 0.5, (1.7725, 49.6)),
    (8.249, 4.33, (1.59551, 39.2)),
    (-31.525, 0.15, None),
    (0.0, 11.69, (1.51633, 64.1)),  # 15
    (0.0, 0.5, None),
    (30.953, 1.81, (1.497, 81.6)),
    (-27.246, 4.52, None),
    (13.258, 3.12, (1.497, 81.6)),
    (-18.661, 0.76, None),  # 20
    (-35.746, 0.75, (2.001, 29.1)),
    (7.125, 5.17, (1.48749, 70.2)),
    (-13.655, 13.21, None),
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
