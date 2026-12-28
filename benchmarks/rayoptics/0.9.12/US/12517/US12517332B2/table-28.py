"""US12517332B2/table-28: wide-angle lens, 12 elements, 5.28 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.28 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.517, 1.75, (2.001, 29.1)),  # 1
    (8.89, 5.0, None),
    (13.302, 0.95, (1.95375, 32.3)),
    (9.773, 5.55, None),
    (-12.578, 0.95, (1.854, 40.4)),  # 5
    (42.227, 1.71, None),
    (-768.01, 3.59, (2.001, 29.1)),
    (-14.928, 1.0, None),
    (0.0, 13.0, (1.51633, 64.1)),
    (0.0, 1.5, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (38.023, 0.7, (1.83481, 42.7)),
    (10.689, 3.8, (1.54072, 47.2)),
    (-13.743, 3.25, None),
    (-17.693, 3.0, (1.51633, 64.1)),  # 15
    (-26.895, 1.53, None),
    (33.783, 3.63, (1.497, 81.5)),
    (-11.38, 0.85, (1.804, 46.6)),
    (-32.6, 0.0, None),
    (39.031, 5.77, (1.497, 81.5)),  # 20
    (-17.536, 0.3, None),
    (43.756, 0.75, (1.95375, 32.3)),
    (9.595, 7.0, (1.497, 81.5)),
    (-29.11, 13.51, None),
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
