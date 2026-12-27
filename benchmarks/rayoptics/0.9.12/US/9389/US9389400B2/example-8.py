"""US9389400B2/example-8: camera lens, 23 elements, 51.514 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 51.514 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (303.4785, 2.39, (1.801, 34.97)),  # 1
    (75.71759, 7.85, (1.497, 81.54)),
    (-338.62836, 0.2, None),
    (67.27723, 6.6, (1.43875, 94.94)),
    (706.55071, 0.2, None),  # 5
    (67.16666, 4.95, (1.497, 81.54)),
    (287.4615, 1.199, None),
    (98.1837, 5.71, (1.72047, 34.71)),
    (-49.05401, 1.55, (1.6223, 53.17)),
    (24.62771, 6.235, None),  # 10
    (-75.51985, 1.26, (1.497, 81.54)),
    (25.58057, 5.388, (1.84661, 23.88)),
    (106.72525, 3.704, None),
    (-31.24101, 1.25, (1.91082, 35.25)),
    (268.03486, 14.153, None),  # 15
    (-521.95122, 2.95, (1.801, 34.97)),
    (-44.70833, 0.1, None),
    (73.37158, 4.31, (1.618, 63.33)),
    (-43.22381, 1.15, (1.80518, 25.42)),
    (0.0, 26.71, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (27.81729, 6.868, (1.497, 81.54)),
    (-57.84476, 0.15, None),
    (34.09999, 2.55, (1.65412, 39.68)),
    (102.68991, 1.61, None),  # 25
    (-54.83237, 1.21, (1.90366, 31.31)),
    (23.14151, 5.662, (1.497, 81.54)),
    (-87.93105, 2.5, None),
    (372.91281, 3.771, (1.80518, 25.42)),
    (-24.31863, 0.95, (1.58913, 61.13)),  # 30
    (36.29877, 3.256, None),
    (-44.08151, 1.05, (1.801, 34.97)),
    (60.80519, 3.831, None),
    (50.53032, 5.748, (1.8, 29.84)),
    (-39.43779, 4.0, None),  # 35
    (48.86127, 8.012, (1.48749, 70.24)),
    (-26.40743, 1.31, (1.80518, 25.42)),
    (-86.68447, 3.157, None),
    (-27.7077, 1.31, (1.91082, 35.25)),
    (-44.10429, 24.901, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.000197, None),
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
