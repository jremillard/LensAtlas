"""US12607826B2/example-4: wide-angle lens, 11 elements, 5.52 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.52 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.962, 1.75, (2.001, 29.1)),  # 1
    (10.032, 5.92, None),
    (14.571, 0.95, (1.95375, 32.3)),
    (9.653, 8.18, None),
    (-14.766, 0.95, (1.883, 40.8)),  # 5
    (28.464, 1.69, None),
    (134.987, 4.09, (2.00069, 25.5)),
    (-18.112, 1.0, None),
    (0.0, 13.0, (1.804, 46.6)),
    (0.0, 3.0, None),  # 10
    (0.0, 0.5, None),  # 11: stop
    (36.531, 0.7, (1.90043, 37.4)),
    (13.128, 3.8, (1.54072, 47.2)),
    (-15.722, 0.25, None),
    (0.0, 12.0, (1.804, 46.6)),  # 15
    (0.0, 1.5, None),
    (12.789, 3.23, (1.43875, 94.7)),
    (-13.722, 0.2, None),
    (-14.62, 0.85, (1.83481, 42.7)),
    (46.52, 3.11, (1.497, 81.5)),  # 20
    (-19.985, 0.3, None),
    (30.29, 0.75, (1.90043, 37.4)),
    (9.71, 6.5, (1.497, 81.5)),
    (-28.547, 15.35, None),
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
