"""US9128271B2/example-2: wide-angle lens, 16 elements, 1 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.6181, 0.47, (1.83481, 42.73)),  # 1
    (6.2625, 0.01, None),
    (2.2509, 0.17, (1.834, 37.16)),
    (1.1452, 0.4, None),
    (1.9944, 0.06, (1.834, 37.16)),  # 5
    (1.0119, 0.47, None),
    (38.8464, 0.06, (1.834, 37.16)),
    (1.5289, 0.23, None),
    (3964.3568, 0.54, (1.8, 29.84)),
    (-3.1807, 0.01, None),  # 10
    (7.1864, 0.85, (1.48749, 70.23)),
    (-0.9088, 0.06, (1.85026, 32.27)),
    (-1.1993, 0.07, None),
    (-2.0523, 0.9, (1.48749, 70.23)),
    (-1.3262, 0.09, None),  # 15
    (0.0, 0.19, None),  # 16: stop
    (-1.1482, 0.06, (1.54072, 47.23)),
    (2.0648, 0.23, (1.84661, 23.78)),
    (-3.8228, 0.48, None),
    (-10.1207, 0.25, (1.497, 81.54)),  # 20
    (-1.8924, 0.01, None),
    (3.9976, 0.34, (1.497, 81.54)),
    (-1.335, 0.07, (1.84661, 23.78)),
    (-4.8819, 0.07, None),
    (3.1036, 0.11, (1.84661, 23.78)),  # 25
    (1.625, 0.1, None),
    (3.0287, 0.63, (1.62041, 60.29)),
    (-1.2664, 0.23, (1.90366, 31.32)),
    (-2.5836, 0.3, None),
    (0.0, 0.14, (1.51632, 64)),  # 30
    (0.0, 1.14, None),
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
