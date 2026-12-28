"""US12607826B2/example-5: wide-angle lens, 11 elements, 5.52 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.52 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.206, 1.75, (2.001, 29.1)),  # 1
    (9.259, 5.0, None),
    (12.311, 0.95, (2.001, 29.1)),
    (9.324, 6.64, None),
    (-14.733, 0.95, (1.95375, 32.3)),  # 5
    (33.722, 1.95, None),
    (137.773, 3.88, (1.8081, 22.8)),
    (-15.142, 1.0, None),
    (0.0, 13.0, (1.804, 46.6)),
    (0.0, 4.75, None),  # 10
    (0.0, 0.5, None),  # 11: stop
    (41.415, 0.7, (1.90043, 37.4)),
    (13.82, 3.8, (1.54072, 47.2)),
    (-16.28, 1.0, None),
    (0.0, 12.0, (1.804, 46.6)),  # 15
    (0.0, 1.5, None),
    (14.453, 3.9, (1.43875, 94.7)),
    (-15.731, 0.2, None),
    (-16.263, 0.85, (1.83481, 42.7)),
    (49.982, 3.7, (1.497, 81.5)),  # 20
    (-18.284, 1.36, None),
    (23.655, 0.75, (1.90043, 37.4)),
    (9.552, 6.35, (1.497, 81.5)),
    (-42.522, 14.83, None),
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
