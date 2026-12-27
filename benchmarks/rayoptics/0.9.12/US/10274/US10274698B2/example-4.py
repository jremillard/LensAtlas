"""US10274698B2/example-4: camera lens, 22 elements, 50.732 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 50.732 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-351.60418, 2.3, (1.48749, 70.24)),  # 1
    (87.03799, 0.12, None),
    (67.61306, 3.582, (1.85896, 22.73)),
    (119.92087, 3.925, None),
    (-676.63823, 2.3, (1.91082, 35.25)),  # 5
    (128.88468, 1.82, None),
    (208.42536, 6.366, (1.43875, 94.66)),
    (-96.09062, 10.616, None),
    (95.1777, 2.2, (1.80518, 25.42)),
    (51.01858, 9.136, (1.43875, 94.66)),  # 10
    (-409.46788, 0.12, None),
    (56.5194, 5.507, (1.7725, 49.6)),
    (189.31203, 7.955, None),
    (409.55538, 2.424, (1.43875, 94.66)),
    (-229.77588, 1.001, None),  # 15
    (37.50405, 1.2, (1.497, 81.54)),
    (26.09863, 4.698, None),
    (-179.58155, 1.2, (1.84763, 43.24)),
    (222.6932, 2.449, None),
    (-72.50144, 1.21, (1.59522, 67.73)),  # 20
    (56.79431, 2.194, (1.84666, 23.78)),
    (159.83989, 11.594, None),
    (-36.19722, 1.2, (1.90043, 37.37)),
    (47.96737, 4.749, (1.80518, 25.43)),
    (-64.37202, 25.324, None),  # 25
    (0.0, 1.55, None),  # 26: stop
    (102.59444, 3.913, (1.56883, 56.04)),
    (-93.22223, 0.2, None),
    (36.43889, 8.532, (1.497, 81.54)),
    (-36.5706, 1.5, (1.80518, 25.42)),  # 30
    (280.95233, 7.05, None),
    (53.20417, 4.981, (1.84667, 23.79)),
    (-89.76146, 0.12, None),
    (24.27137, 6.406, (1.60311, 60.64)),
    (-84.42265, 2.0, (1.95375, 32.32)),  # 35
    (19.55041, 11.494, None),
    (179.55567, 2.586, (1.62004, 36.26)),
    (-68.02772, 1.769, None),
    (-26.81778, 1.201, (1.788, 47.37)),
    (-56.73936, 5.0, None),  # 40
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 27.093, None),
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
