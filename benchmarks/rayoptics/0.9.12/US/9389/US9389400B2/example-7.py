"""US9389400B2/example-7: camera lens, 23 elements, 51.516 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 51.516 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (358.57195, 2.32, (1.801, 34.97)),  # 1
    (85.0978, 7.2, (1.497, 81.54)),
    (-386.19076, 0.2, None),
    (72.25745, 6.972, (1.43875, 94.94)),
    (0.0, 0.2, None),  # 5
    (69.93587, 5.2, (1.497, 81.54)),
    (235.70554, 1.191, None),
    (96.21157, 6.291, (1.72047, 34.71)),
    (-43.59489, 1.53, (1.6223, 53.17)),
    (24.59706, 5.6, None),  # 10
    (-73.2912, 1.41, (1.497, 81.54)),
    (27.09637, 4.0, (1.84661, 23.88)),
    (123.98633, 2.799, None),
    (-30.96977, 1.2, (1.91082, 35.25)),
    (353.74684, 14.409, None),  # 15
    (-406.80952, 2.85, (1.801, 34.97)),
    (-43.60631, 0.1, None),
    (74.86402, 4.26, (1.618, 63.33)),
    (-43.68363, 1.17, (1.80518, 25.42)),
    (0.0, 29.09, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (28.04424, 7.05, (1.497, 81.54)),
    (-59.60296, 0.15, None),
    (34.7725, 2.57, (1.65412, 39.68)),
    (89.21437, 1.8, None),  # 25
    (-51.39895, 1.11, (1.90366, 31.31)),
    (24.25217, 5.266, (1.497, 81.54)),
    (-60.88125, 2.8, None),
    (733.80887, 3.771, (1.80518, 25.42)),
    (-23.2969, 0.95, (1.58913, 61.13)),  # 30
    (39.10301, 2.801, None),
    (-39.71546, 1.0, (1.801, 34.97)),
    (62.3488, 4.199, None),
    (54.23606, 5.285, (1.8, 29.84)),
    (-37.12789, 4.367, None),  # 35
    (51.75623, 6.461, (1.48749, 70.24)),
    (-25.77385, 1.31, (1.80518, 25.42)),
    (-86.83396, 4.4, None),
    (-27.4397, 1.26, (1.91082, 35.25)),
    (-40.9808, 25.514, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.000804, None),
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
