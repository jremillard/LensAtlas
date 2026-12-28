"""US12050364B2/example-4: wide-angle lens, 9 elements, 3.21 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 3.21 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.986, 1.9, (2.001, 29.1)),  # 1
    (11.822, 12.43, None),
    (-30.002, 1.05, (1.90043, 37.4)),
    (22.685, 14.27, None),
    (-37.095, 5.04, (1.90366, 31.3)),  # 5
    (-20.209, 18.56, None),
    (0.0, 16.9, (1.8515, 40.8)),
    (0.0, 10.0, None),
    (0.0, 1.26, None),  # 9: stop
    (16.261, 0.5, (1.90043, 37.4)),  # 10
    (8.175, 2.45, (1.6398, 34.5)),
    (33.379, 0.41, None),
    (0.0, 8.54, (1.8515, 40.8)),
    (0.0, 2.42, None),
    (64.655, 1.72, (1.48749, 70.2)),  # 15
    (-38.843, 5.0, None),
    (11.372, 2.91, (1.497, 81.6)),
    (-63.549, 0.6, None),
    (33.099, 0.75, (1.95375, 32.3)),
    (6.951, 4.8, (1.497, 81.6)),  # 20
    (-37.414, 13.21, None),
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
