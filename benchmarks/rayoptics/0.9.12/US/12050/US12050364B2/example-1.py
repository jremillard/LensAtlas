"""US12050364B2/example-1: wide-angle lens, 10 elements, 3.21 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.21 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.291, 1.9, (2.001, 29.1)),  # 1
    (11.855, 12.09, None),
    (-45.428, 1.05, (1.713, 53.9)),
    (15.009, 10.52, None),
    (-35.359, 0.85, (1.90043, 37.4)),  # 5
    (28.556, 1.35, None),
    (41.9, 3.9, (1.60342, 38)),
    (-15.226, 7.1, None),
    (0.0, 11.37, (1.8515, 40.8)),
    (0.0, 6.96, None),  # 10
    (0.0, 1.74, None),  # 11: stop
    (-358.576, 0.5, (1.755, 52.3)),
    (10.047, 3.13, (1.5927, 35.3)),
    (-21.792, 0.5, None),
    (0.0, 11.37, (1.8515, 40.8)),  # 15
    (0.0, 0.5, None),
    (16.882, 2.5, (1.48749, 70.2)),
    (-143.856, 3.78, None),
    (15.011, 2.75, (1.497, 81.6)),
    (-44.314, 0.59, None),  # 20
    (39.517, 0.75, (2.00069, 25.5)),
    (7.122, 5.92, (1.497, 81.6)),
    (-38.109, 13.21, None),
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
