"""US9857573B2/example-8: telephoto lens, 21 elements, 144.115 mm, f/4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 144.115 / 4.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (212.35539, 2.22, (1.816, 46.62)),  # 1
    (95.18081, 8.438, (1.497, 81.54)),
    (-5352.69979, 0.1, None),
    (97.19575, 7.794, (1.497, 81.54)),
    (3569.72565, 67.325, None),  # 5
    (-1035.11505, 3.647, (1.738, 32.26)),
    (-43.87339, 1.0, (1.801, 34.97)),
    (-192.33037, 1.0, None),
    (-798.53909, 1.01, (1.72916, 54.68)),
    (25.08611, 3.212, (1.80518, 25.42)),  # 10
    (47.70304, 2.731, None),
    (-77.4338, 1.0, (1.91082, 35.25)),
    (406.69358, 16.789, None),
    (95.54044, 4.039, (1.497, 81.54)),
    (-60.88528, 0.1, None),  # 15
    (54.73332, 3.551, (1.58144, 40.75)),
    (-222.60779, 0.1, None),
    (29.15355, 5.233, (1.497, 81.54)),
    (-84.20866, 1.0, (1.9165, 31.6)),
    (31.50556, 0.25, None),  # 20
    (22.36049, 5.25, (1.717, 47.93)),
    (-70.12504, 1.0, (1.6516, 58.55)),
    (19.36813, 2.705, None),
    (0.0, 7.697, None),  # 24: stop
    (35.91871, 2.799, (1.51742, 52.43)),  # 25
    (156.71491, 1.0, None),
    (86.24955, 3.482, (1.51742, 52.43)),
    (-29.49271, 1.0, (1.61405, 54.99)),
    (-110.87437, 12.949, None),
    (228.50744, 1.0, (1.755, 52.32)),  # 30
    (21.26842, 2.6, None),
    (64.84575, 1.01, (1.618, 63.33)),
    (16.32979, 3.042, (1.804, 46.58)),
    (34.0417, 7.996, None),
    (423.6305, 4.553, (1.788, 47.37)),  # 35
    (-54.10936, 28.165, None),
    (0.0, 2.15, (1.54763, 54.99)),
    (0.0, 0.7, (1.49784, 54.95)),
    (0.0, 1.0, None),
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
