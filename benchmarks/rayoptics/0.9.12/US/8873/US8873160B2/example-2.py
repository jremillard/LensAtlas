"""US8873160B2/example-2: telephoto lens, 13 elements, 75.91 mm, f/3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 75.91 / 3.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8316.838, 4.5, (1.65231, 32.49)),  # 1
    (-45.159, 0.1, None),
    (59.876, 3.59, (1.62974, 58.85)),
    (-301.934, 1.3, None),
    (-47.65, 1.6, (1.87324, 34.37)),  # 5
    (-1908.805, 0.1, None),
    (25.401, 4.06, (1.49179, 69.74)),
    (295.878, 4.81, None),
    (-2492.55, 1.2, (1.7154, 48.47)),
    (16.137, 3.02, None),  # 10
    (-52.153, 1.2, (1.64041, 33.48)),
    (16.24, 3.07, (1.86343, 34.31)),
    (-69.922, 6.09, None),
    (0.0, 8.0, None),  # 14: stop
    (80.673, 2.96, (1.50793, 67.92)),  # 15
    (-57.818, 0.1, None),
    (44.229, 4.0, (1.69458, 55.94)),
    (-19.099, 1.2, (1.85141, 25.2)),
    (-52.733, 0.1, None),
    (54.807, 1.2, (1.83657, 43.81)),  # 20
    (15.108, 25.52, None),
    (-28.418, 1.2, (1.488, 70.2)),
    (40.0, 4.5, (1.86821, 31.76)),
    (-34.056, 17.15, None),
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
