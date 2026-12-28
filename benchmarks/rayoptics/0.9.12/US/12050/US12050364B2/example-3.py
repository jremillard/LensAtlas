"""US12050364B2/example-3: wide-angle lens, 10 elements, 3.21 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.21 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.436, 1.9, (2.00069, 25.5)),  # 1
    (12.088, 12.33, None),
    (-49.357, 1.05, (2.001, 29.1)),
    (32.411, 3.0, None),
    (-112.521, 0.85, (2.001, 29.1)),  # 5
    (35.545, 14.4, None),
    (-202.852, 3.9, (2.001, 29.1)),
    (-32.408, 13.54, None),
    (0.0, 11.62, (1.8515, 40.8)),
    (0.0, 4.23, None),  # 10
    (0.0, 4.8, None),  # 11: stop
    (65.452, 0.5, (1.71999, 50.2)),
    (8.044, 2.9, (1.5927, 35.3)),
    (-87.265, 0.15, None),
    (0.0, 11.62, (1.8515, 40.8)),  # 15
    (0.0, 0.5, None),
    (17.805, 1.91, (1.48749, 70.2)),
    (-43.242, 4.87, None),
    (14.578, 2.82, (1.497, 81.6)),
    (-35.244, 0.78, None),  # 20
    (-736.379, 0.75, (2.00069, 25.5)),
    (7.315, 5.03, (1.497, 81.6)),
    (-19.079, 13.21, None),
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
