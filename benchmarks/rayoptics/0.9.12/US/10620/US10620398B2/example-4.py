"""US10620398B2/example-4: telephoto lens, 15 elements, 117.856 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 117.856 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (385.00082, 3.182, (1.48749, 70.24)),  # 1
    (-388.34694, 0.3, None),
    (236.78623, 4.424, (1.43875, 94.66)),
    (-183.24682, 0.1, None),
    (114.33147, 3.916, (1.43875, 94.66)),  # 5
    (3046.45858, 0.1, None),
    (79.48954, 6.51, (1.65412, 39.68)),
    (-138.02026, 1.4, (1.7725, 49.6)),
    (179.44322, 4.446, None),
    (-256.3747, 1.2, (1.5168, 64.2)),  # 10
    (51.24453, 52.036, None),
    (44.61272, 3.514, (1.43875, 94.66)),
    (-176.19612, 0.1, None),
    (49.0253, 1.01, (1.76182, 26.52)),
    (24.09456, 4.4, (1.497, 81.54)),  # 15
    (-3484.89243, 2.0, None),
    (0.0, 2.0, None),  # 17: stop
    (-83.72966, 1.0, (1.85478, 24.8)),
    (32.40225, 0.684, None),
    (49.41898, 3.4, (1.883, 40.76)),  # 20
    (-77.01013, 1.8, None),
    (-1228.80819, 0.91, (1.673, 38.15)),
    (15.625, 3.46, (2.00069, 25.46)),
    (22.88396, 3.5, None),
    (-70.17669, 1.5, (1.62041, 60.29)),  # 25
    (167.16281, 4.439, None),
    (94.9581, 5.615, (1.85478, 24.8)),
    (-44.35792, 42.193, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 30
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
