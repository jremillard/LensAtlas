"""US9423596B2/example-4: camera lens, 20 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.0436, 0.39, (1.7725, 49.6)),  # 1
    (6.6882, 0.01, None),
    (1.5472, 0.11, (1.56883, 56.36)),
    (0.9213, 0.52, None),
    (4.013, 0.07, (1.84661, 23.78)),  # 5
    (0.968, 0.34, None),
    (-9.287, 0.07, (1.52249, 59.84)),
    (2.0845, 0.58, None),
    (7.478, 0.5, (1.834, 37.16)),
    (-0.9126, 0.0, (1.56002, 37.65)),  # 10
    (-0.9126, 0.05, (1.7847, 26.29)),
    (-4.1731, 0.18, None),
    (12.0559, 0.13, (1.84661, 23.78)),
    (-7.0047, 0.29, None),
    (-2.301, 0.05, (1.816, 46.62)),  # 15
    (13.355, 0.0, (1.56002, 37.65)),
    (13.355, 0.2, (1.84661, 23.78)),
    (-2.0863, 0.01, None),
    (1.1627, 0.13, (1.48749, 70.23)),
    (1.6576, 0.23, None),  # 20
    (0.0, 0.16, None),  # 21: stop
    (2.3427, 0.07, (1.56732, 42.82)),
    (1.3539, 0.34, None),
    (3.639, 0.09, (1.74, 28.3)),
    (1.1022, 0.0, (1.56002, 37.65)),  # 25
    (1.1022, 0.25, (1.497, 81.54)),
    (-4.3854, 0.02, None),
    (22.5077, 0.26, (1.497, 81.54)),
    (-0.8813, 0.0, (1.56002, 37.65)),
    (-0.8813, 0.07, (1.7847, 26.29)),  # 30
    (-3.1054, 0.21, None),
    (4.2973, 0.26, (1.6779, 55.34)),
    (-2.2915, 0.14, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 1.33, None),  # 35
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
