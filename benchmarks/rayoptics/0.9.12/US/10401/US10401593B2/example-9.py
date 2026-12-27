"""US10401593B2/example-9: camera lens, 9 elements, 16.251 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.251 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.97009, 3.0, (1.85896, 22.73)),  # 1
    (12.06472, 2.7, None),
    (0.0, 1.4, (1.5168, 64.2)),
    (12.44048, 5.563, None),
    (24.28282, 4.5, (1.804, 46.58)),  # 5
    (-14.45947, 1.26, (1.51742, 52.43)),
    (-308.5578, 8.331, None),
    (0.0, 1.032, None),  # 8: stop
    (12.14036, 3.7, (1.95375, 32.32)),
    (40.09335, 0.9, None),  # 10
    (0.0, 1.0, (1.87614, 21.19)),
    (10.15102, 1.8, None),
    (62.9512, 5.01, (1.59522, 67.73)),
    (-8.1, 1.763, (2.00069, 25.46)),
    (-15.21517, 0.1, None),  # 15
    (115.19402, 2.5, (2.001, 29.13)),
    (-38.51715, 5.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 9.04, None),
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
