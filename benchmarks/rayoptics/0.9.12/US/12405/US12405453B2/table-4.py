"""US12405453B2/table-4: telephoto lens, 25 elements, 780 mm, f/5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 780 / 5.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (148.873, 15.64, (1.59349, 67)),  # 1
    (588.063, 117.9, None),
    (89.476, 14.55, (1.437, 95.1)),
    (-297.675, 0.2, None),
    (-288.374, 2.1, (1.8061, 33.3)),  # 5
    (66.359, 2.06, None),
    (66.691, 12.93, (1.437, 95.1)),
    (14668.598, 17.05, None),
    (64.298, 6.21, (1.89286, 20.4)),
    (132.593, 0.32, None),  # 10
    (69.442, 2.72, (1.834, 37.2)),
    (38.71, 9.67, (1.43875, 94.7)),
    (95.465, 9.65, None),
    (0.0, 4.5, None),  # 14: stop
    (-477.364, 1.9, (1.618, 63.4)),  # 15
    (61.827, 32.21, None),
    (115.625, 2.1, (1.89286, 20.4)),
    (72.037, 7.2, (1.53172, 48.8)),
    (-92.175, 2.1, None),
    (110.462, 5.13, (1.8061, 33.3)),  # 20
    (-136.74, 1.6, (1.53775, 74.7)),
    (39.052, 4.91, None),
    (-91.721, 1.6, (1.72916, 54.7)),
    (73.953, 6.75, None),
    (87.265, 6.0, (1.65412, 39.7)),  # 25
    (-746.562, 2.75, None),
    (92.618, 10.23, (1.72047, 34.7)),
    (-56.836, 2.1, (1.8081, 22.8)),
    (-669.731, 1.64, None),
    (145.532, 1.4, (1.92286, 20.9)),  # 30
    (64.398, 6.12, (1.497, 81.5)),
    (-62.12, 3.3, None),
    (-93.129, 1.3, (1.7725, 49.6)),
    (21.107, 10.15, (1.71736, 29.5)),
    (-32.887, 0.9, None),  # 35
    (-24.583, 1.5, (1.72916, 54.7)),
    (38.446, 9.51, (1.54072, 47.2)),
    (-22.396, 0.38, None),
    (-35.368, 1.3, (1.6516, 58.5)),
    (45.856, 0.3, None),  # 40
    (38.488, 8.05, (1.738, 32.3)),
    (-25.087, 1.3, (1.92286, 20.9)),
    (-714.778, 87.88, None),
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
