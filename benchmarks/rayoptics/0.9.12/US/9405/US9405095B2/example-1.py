"""US9405095B2/example-1: camera lens, 9 elements, 100 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 1.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.32644, 8.595, (1.744, 44.78)),  # 1
    (671.19394, 0.133, None),
    (56.55478, 11.199, (1.8061, 33.27)),
    (90.66373, 6.739, None),
    (144.99505, 6.342, (1.497, 81.54)),  # 5
    (655.54098, 1.843, (1.84661, 23.78)),
    (31.22907, 19.6, None),
    (0.0, 10.32, None),  # 8: stop
    (-27.21338, 1.941, (1.51742, 52.43)),
    (319.36441, 12.741, (1.618, 63.33)),  # 10
    (-37.41115, 0.135, None),
    (235.29912, 5.172, (1.71299, 53.87)),
    (-94.97119, 5.942, None),
    (216.03099, 10.662, (1.497, 81.54)),
    (-86.45397, 3.989, (1.58144, 40.75)),  # 15
    (-411.54561, 4.937, None),
    (0.0, 3.0, (1.58832, 41.28)),
    (0.0, 41.066, None),
    (0.0, 1.333, (1.5168, 64.2)),
    (0.0, 0.267, None),  # 20
    (0.0, 1.733, (1.5168, 64.2)),
    (0.0, 7.736, None),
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
