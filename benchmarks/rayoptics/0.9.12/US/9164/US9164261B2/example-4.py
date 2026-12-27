"""US9164261B2/example-4: camera lens, 14 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.920064, 0.4627, (1.59551, 39.24)),  # 1
    (7.618538, 0.0083, None),
    (2.027837, 0.0999, (1.58913, 61.14)),
    (1.2074, 0.4094, None),
    (5.588599, 0.0788, (1.84666, 23.78)),  # 5
    (1.13335, 0.473, None),
    (-2.822154, 1.2088, (1.48749, 70.23)),
    (-1.985425, 0.011, None),
    (1.89277, 0.0719, (1.58313, 59.38)),
    (1.079113, 0.1522, None),  # 10
    (2.679099, 0.7939, (1.72825, 28.46)),
    (52.85015, 0.2274, None),
    (0.0, 0.2365, None),  # 13: stop
    (-2.26444, 0.0863, (1.804, 46.57)),
    (1.433702, 0.5781, (1.65412, 39.68)),  # 15
    (-2.043813, 0.0105, None),
    (2.159277, 0.4727, (1.497, 81.54)),
    (-1.896817, 0.1653, None),
    (1.98553, 0.4467, (1.497, 81.54)),
    (-1.388557, 0.0552, (1.804, 46.57)),  # 20
    (-3.147575, 0.1154, None),
    (-104.787839, 0.0621, (1.6398, 34.46)),
    (1.093986, 0.1719, None),
    (1.983428, 0.5685, (1.58913, 61.14)),
    (-0.951036, 0.0621, (1.72825, 28.46)),  # 25
    (-6.017448, 0.2628, None),
    (0.0, 0.1188, (1.51633, 64.14)),
    (0.0, 0.9329, None),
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
