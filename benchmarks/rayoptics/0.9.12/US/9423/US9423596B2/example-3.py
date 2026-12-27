"""US9423596B2/example-3: camera lens, 19 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.7506, 0.31, (1.7725, 49.6)),  # 1
    (10.2386, 0.02, None),
    (1.8527, 0.07, (1.618, 63.33)),
    (1.0431, 0.54, None),
    (6.0226, 0.07, (1.84661, 23.78)),  # 5
    (1.0148, 0.36, None),
    (7.6122, 0.12, (1.48749, 70.23)),
    (2.1337, 0.67, None),
    (7.9118, 0.46, (1.90366, 31.32)),
    (-0.9529, 0.0, (1.56002, 37.65)),  # 10
    (-0.9529, 0.07, (1.84661, 23.78)),
    (-4.0727, 0.16, None),
    (-2.1202, 0.05, (1.62041, 60.29)),
    (32.6064, 0.0, (1.56002, 37.65)),
    (32.6064, 0.17, (1.84661, 23.78)),  # 15
    (-2.1682, 0.43, None),
    (1.249, 0.12, (1.51823, 58.9)),
    (1.8697, 0.22, None),
    (0.0, 0.27, None),  # 19: stop
    (2.4552, 0.13, (1.51742, 52.43)),  # 20
    (1.4662, 0.25, None),
    (2.7258, 0.08, (1.80518, 25.42)),
    (1.167, 0.0, (1.56002, 37.65)),
    (1.167, 0.22, (1.497, 81.54)),
    (-4.7751, 0.01, None),  # 25
    (8.57, 0.27, (1.497, 81.54)),
    (-0.9612, 0.0, (1.56002, 37.65)),
    (-0.9612, 0.07, (1.84661, 23.78)),
    (-3.0297, 0.31, None),
    (9.064, 0.21, (1.7495, 35.28)),  # 30
    (-2.4861, 1.02, None),
    (0.0, 0.11, (1.51633, 64.14)),
    (0.0, 0.48, None),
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
