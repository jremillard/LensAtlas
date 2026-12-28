"""US12607826B2/example-2: wide-angle lens, 11 elements, 5.23 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.23 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.662, 1.75, (2.001, 29.1)),  # 1
    (10.632, 6.34, None),
    (15.903, 0.95, (1.95375, 32.3)),
    (10.31, 7.56, None),
    (-14.405, 0.95, (1.883, 40.8)),  # 5
    (63.419, 1.71, None),
    (-684.604, 3.97, (2.00069, 25.5)),
    (-17.774, 6.9, None),
    (0.0, 13.0, (1.804, 46.6)),
    (0.0, 3.0, None),  # 10
    (0.0, 0.5, None),  # 11: stop
    (54.465, 0.7, (1.90043, 37.4)),
    (16.308, 3.8, (1.54072, 47.2)),
    (-18.168, 0.25, None),
    (0.0, 12.0, (1.804, 46.6)),  # 15
    (0.0, 1.5, None),
    (12.316, 3.7, (1.43875, 94.7)),
    (-14.278, 0.2, None),
    (-14.474, 0.85, (1.83481, 42.7)),
    (-52.284, 2.5, (1.497, 81.5)),  # 20
    (-24.541, 2.23, None),
    (30.55, 0.75, (1.90043, 37.4)),
    (8.684, 6.5, (1.497, 81.5)),
    (-29.335, 13.8, None),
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
