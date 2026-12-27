"""US9389400B2/example-3: camera lens, 23 elements, 50.359 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 50.359 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (263.09263, 2.312, (1.881, 40.14)),  # 1
    (65.86876, 7.199, (1.497, 81.54)),
    (-571.641, 0.262, None),
    (65.97392, 6.2, (1.45562, 91.31)),
    (1175.27258, 0.209, None),  # 5
    (81.36467, 5.5, (1.53775, 74.7)),
    (614.16494, 1.199, None),
    (120.18724, 5.912, (1.72047, 34.71)),
    (-42.77946, 1.2, (1.6223, 53.17)),
    (26.3017, 5.468, None),  # 10
    (-3031.67199, 1.009, (1.43875, 94.94)),
    (24.69032, 4.403, (1.84661, 23.88)),
    (52.10852, 4.001, None),
    (-29.01944, 0.999, (1.883, 40.76)),
    (677.75184, 16.502, None),  # 15
    (-624.58221, 3.099, (1.91082, 35.25)),
    (-48.99609, 0.1, None),
    (84.61141, 4.859, (1.62041, 60.29)),
    (-45.52887, 1.1, (1.84666, 23.78)),
    (-11814.82817, 32.001, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (28.94841, 7.001, (1.497, 81.54)),
    (-70.94964, 2.298, None),
    (35.48837, 2.499, (1.65412, 39.68)),
    (125.19811, 1.799, None),  # 25
    (-55.44889, 1.21, (1.90366, 31.31)),
    (24.47948, 7.501, (1.497, 81.54)),
    (-71.45146, 2.001, None),
    (93.11345, 4.16, (1.80518, 25.42)),
    (-26.87211, 0.849, (1.58313, 59.37)),  # 30
    (26.83474, 3.501, None),
    (-31.98401, 0.901, (1.801, 34.97)),
    (64.79704, 2.718, None),
    (52.3416, 5.499, (1.8, 29.84)),
    (-36.46191, 4.001, None),  # 35
    (56.45949, 7.31, (1.48749, 70.24)),
    (-23.44294, 1.199, (1.80518, 25.42)),
    (-60.82914, 2.999, None),
    (-26.37941, 1.199, (1.91082, 35.25)),
    (-35.96318, 22.238, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.00719, None),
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
