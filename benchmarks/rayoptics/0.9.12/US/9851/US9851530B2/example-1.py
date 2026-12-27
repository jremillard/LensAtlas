"""US9851530B2/example-1: camera lens, 12 elements, 35.018 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35.018 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.55758, 3.152, (1.72916, 54.68)),  # 1
    (-192.45325, 0.1, None),
    (28.23376, 4.308, (1.80518, 25.42)),
    (15.68154, 3.142, None),
    (16.9414, 3.148, (1.91999, 19)),  # 5
    (19.78374, 4.588, None),
    (0.0, 3.509, None),  # 7: stop
    (-25.31788, 0.888, (1.71247, 29.38)),
    (200.57373, 3.61, None),
    (-12.47483, 0.519, (1.87547, 21.23)),  # 10
    (-190.84226, 5.205, (1.74062, 53.94)),
    (-16.77576, 0.1, None),
    (-133.79642, 3.93, (2.00272, 19.32)),
    (-27.59366, 8.702, None),
    (33.22955, 6.644, (1.497, 81.61)),  # 15
    (-38.33609, 0.962, (1.80738, 47.26)),
    (-121.46428, 16.682, None),
    (36.16521, 3.266, (2.00001, 24.06)),
    (19.26489, 6.005, (1.497, 81.54)),
    (-585.2393, 2.0, None),  # 20
    (59.19452, 3.0, (1.516, 64.38)),
    (376.25883, 2.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 14.238, None),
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
