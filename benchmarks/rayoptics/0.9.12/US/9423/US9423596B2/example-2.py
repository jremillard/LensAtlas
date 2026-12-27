"""US9423596B2/example-2: camera lens, 19 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.9025, 0.25, (1.7725, 49.6)),  # 1
    (10.8485, 0.01, None),
    (2.6263, 0.07, (1.618, 63.33)),
    (0.9882, 0.54, None),
    (4.7821, 0.07, (1.80518, 25.42)),  # 5
    (1.1788, 0.39, None),
    (4.7936, 0.07, (1.48749, 70.23)),
    (2.025, 0.56, None),
    (7.2681, 0.51, (1.90366, 31.32)),
    (-0.9675, 0.0, (1.56002, 37.65)),  # 10
    (-0.9675, 0.07, (1.84661, 23.78)),
    (-3.7364, 0.24, None),
    (-1.9899, 0.05, (1.6134, 44.27)),
    (11.2136, 0.0, (1.56002, 37.65)),
    (11.2136, 0.2, (1.7847, 26.29)),  # 15
    (-2.0835, 0.42, None),
    (0.0, 0.19, None),  # 17: stop
    (1.1966, 0.13, (1.51823, 58.9)),
    (1.8536, 0.35, None),
    (2.2069, 0.07, (1.48749, 70.23)),  # 20
    (1.2994, 0.23, None),
    (2.4302, 0.08, (1.80518, 25.42)),
    (1.1385, 0.0, (1.56002, 37.65)),
    (1.1385, 0.23, (1.497, 81.54)),
    (-4.4382, 0.01, None),  # 25
    (4.9724, 0.26, (1.497, 81.54)),
    (-1.0627, 0.0, (1.56002, 37.65)),
    (-1.0627, 0.14, (1.80518, 25.42)),
    (-3.9192, 0.14, None),
    (59.8513, 0.16, (1.8, 29.84)),  # 30
    (-2.9973, 1.21, None),
    (0.0, 0.11, (1.51633, 64.14)),
    (0.0, 0.29, None),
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
