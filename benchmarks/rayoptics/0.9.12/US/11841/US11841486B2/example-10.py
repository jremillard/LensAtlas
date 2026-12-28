"""US11841486B2/example-10: telephoto lens, 16 elements, 87.302 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 87.302 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (272.44778, 3.3, (2.0509, 26.94)),  # 1
    (1081.40696, 0.1, None),
    (89.65014, 3.0, (1.59282, 68.62)),
    (152.15669, 0.1, None),
    (74.09242, 6.0, (1.59282, 68.62)),  # 5
    (263.34977, 0.1, None),
    (107.02621, 1.5, (1.85896, 22.73)),
    (78.42749, 10.01, (1.76212, 31.6)),
    (-175.82899, 1.0, None),
    (-144.21433, 1.5, (1.85896, 22.73)),  # 10
    (80.87758, 4.51, (1.56883, 56.36)),
    (716.45491, 5.217, None),
    (0.0, 5.0, None),  # 13: stop
    (-38.44224, 1.0, (1.87904, 40.1)),
    (130.29249, 6.01, (1.5941, 60.47)),  # 15
    (-33.25476, 0.6, None),
    (-351.00941, 4.0, (2.00272, 19.32)),
    (-45.80501, 1.5, (1.64173, 39.35)),
    (36.04598, 15.702, None),
    (43.30755, 7.389, (1.59522, 67.73)),  # 20
    (-236.34955, 0.1, None),
    (90.49741, 7.652, (1.83481, 42.72)),
    (-46.09199, 1.36, (1.6727, 32.1)),
    (27.92315, 4.075, None),
    (30.7485, 9.035, (1.65463, 48.36)),  # 25
    (-201.70415, 2.1, None),
    (-51.13607, 1.35, (1.48749, 70.44)),
    (76.1289, 21.401, None),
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
