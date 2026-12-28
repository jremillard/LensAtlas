"""US11892708B2/example-5: wide-angle lens, 11 elements, 3.02 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.02 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.335, 1.1, (2.001, 29.1)),  # 1
    (7.424, 6.76, None),
    (286.662, 0.6, (2.001, 29.1)),
    (12.363, 4.48, None),
    (-12.962, 0.6, (1.883, 40.8)),  # 5
    (18.337, 1.15, None),
    (31.801, 3.11, (1.84666, 23.9)),
    (-12.417, 3.47, None),
    (0.0, 10.0, (1.51633, 64.1)),
    (0.0, 6.85, None),  # 10
    (0.0, 0.15, None),  # 11: stop
    (26.581, 0.8, (1.883, 40.8)),
    (8.264, 0.15, None),
    (8.47, 4.38, (1.54072, 47.2)),
    (-13.128, 2.17, None),  # 15
    (0.0, 10.0, (1.51633, 64.1)),
    (0.0, 1.03, None),
    (9.163, 2.19, (1.43875, 94.7)),
    (-230.699, 0.13, None),
    (23.408, 0.5, (2.001, 29.1)),  # 20
    (6.789, 3.52, (1.497, 81.5)),
    (-14.303, 0.15, None),
    (-50.245, 0.5, (2.001, 29.1)),
    (11.044, 2.7, (1.8081, 22.8)),
    (-33.265, 13.5, None),  # 25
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
