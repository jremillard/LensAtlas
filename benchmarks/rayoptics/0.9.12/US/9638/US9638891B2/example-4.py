"""US9638891B2/example-4: camera lens, 8 elements, 16.011 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.011 / 2.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.02553, 3.12, (1.5168, 64.2)),  # 1
    (-69.76214, 0.1, None),
    (10.26887, 3.47, (1.48749, 70.24)),
    (5.83708, 4.95, None),
    (-7.40582, 0.89, (1.52249, 59.83)),  # 5
    (16.27926, 0.78, None),
    (0.0, 3.39, (1.71299, 53.87)),
    (-11.64172, 1.5, None),
    (0.0, 1.79, None),  # 9: stop
    (0.0, 3.77, (1.62041, 60.29)),  # 10
    (-8.141, 2.66, (1.84666, 23.78)),
    (-11.59162, 0.1, None),
    (20.52406, 0.96, (1.59551, 39.24)),
    (8.238, 3.26, (1.497, 81.54)),
    (-281.17808, 14.64, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.998, None),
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
