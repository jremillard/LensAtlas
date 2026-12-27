"""US9158096B2/table-5: camera lens, 10 elements, 44.77 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 44.77 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.356, 3.332, (1.48749, 70.4)),  # 1
    (-115.353, 1.988, None),
    (37.571, 3.958, (1.497, 81.6)),
    (187.856, 0.1, None),
    (17.235, 4.854, (1.43875, 95)),  # 5
    (76.924, 2.833, None),
    (-281.464, 1.0, (1.8, 29.9)),
    (40.358, 2.513, None),
    (19.891, 0.8, (1.83481, 42.7)),
    (9.024, 4.257, (1.6516, 58.5)),  # 10
    (-110.946, 2.0, None),
    (-219.392, 1.931, (1.84666, 23.8)),
    (-14.394, 1.0, (1.70154, 41.2)),
    (8.389, 3.255, None),
    (0.0, 1.495, None),  # 15: stop
    (75.119, 1.0, (1.834, 37.3)),
    (7.087, 3.0, (1.883, 40.8)),
    (-47.869, 7.0, None),
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 2.710369, None),  # 20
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
