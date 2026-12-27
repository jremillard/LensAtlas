"""US8305687B2/embodiment-3: camera lens, 18 elements, 72.1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 72.1 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (153.952, 2.2, (1.83481, 42.7)),  # 1
    (73.549, 10.0, (1.48749, 70.4)),
    (546.771, 0.1, None),
    (74.057, 7.5, (1.497, 81.6)),
    (161.838, 14.16, None),  # 5
    (74.341, 2.5, (1.84666, 23.8)),
    (62.372, 2.625, None),
    (85.461, 8.23, (1.62041, 60.3)),
    (0.0, 2.52, None),
    (0.0, 1.9, (1.7552, 27.5)),  # 10
    (34.274, 5.695, None),
    (-117.046, 1.8, (1.48749, 70.4)),
    (37.574, 7.0, (1.92286, 20.9)),
    (0.0, 2.417, None),
    (-66.646, 1.9, (1.8061, 40.7)),  # 15
    (0.0, 40.354, None),
    (-743.039, 5.0, (1.497, 81.6)),
    (-101.925, 0.2, None),
    (120.554, 8.0, (1.48749, 70.4)),
    (-50.222, 2.0, (1.7495, 35)),  # 20
    (-108.301, 11.683, None),
    (0.0, 1.0, None),  # 22: stop
    (43.248, 2.0, (1.80518, 25.5)),
    (25.085, 9.5, (1.6968, 55.5)),
    (63.37, 14.035, None),  # 25
    (60.234, 13.95, (1.84666, 23.8)),
    (-34.954, 3.0, (1.72342, 38)),
    (35.829, 6.484, None),
    (53.989, 9.0, (1.48749, 70.4)),
    (-25.86, 2.2, (1.84666, 23.8)),  # 30
    (-93.097, 56.27, None),
    (0.0, 3.0, (1.51872, 64.2)),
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
