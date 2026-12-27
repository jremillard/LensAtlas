"""US7643228B2/embodiment-10: telephoto lens, 16 elements, 294 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 294 / 4.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (117.454, 9.46, (1.7576, 51)),  # 1
    (-286.088, 0.39, (1.7088, 21.6)),
    (-247.645, 0.05, (1.5963, 13.9)),
    (-308.068, 0.15, None),
    (112.842, 6.22, (1.487, 70.4)),  # 5
    (834.964, 5.13, None),
    (-256.907, 3.4, (1.8564, 25.1)),
    (203.308, 0.15, None),
    (50.401, 7.14, (1.487, 70.4)),
    (114.624, 8.24, None),  # 10
    (48.365, 3.0, (1.6192, 60.3)),
    (33.797, 11.11, None),
    (0.0, 0.0, None),  # 13: stop
    (0.0, 4.0, None),
    (165.324, 3.2, (1.7329, 26.9)),  # 15
    (-177.058, 2.0, (1.885, 41)),
    (81.708, 33.37, None),
    (101.698, 1.6, (1.85, 23)),
    (27.778, 6.64, (1.6195, 36.2)),
    (-55.388, 0.4, None),  # 20
    (74.332, 4.06, (1.8615, 27)),
    (-51.973, 1.5, (1.78, 50)),
    (25.549, 5.92, None),
    (-27.265, 1.5, (1.78, 50)),
    (-57.332, 2.68, None),  # 25
    (46.891, 7.0, (1.5388, 48.1)),
    (-30.034, 2.73, (1.885, 41)),
    (-70.163, 65.50864, None),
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
print(json.dumps(out))
