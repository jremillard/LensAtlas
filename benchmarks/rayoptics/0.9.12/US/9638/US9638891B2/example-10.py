"""US9638891B2/example-10: camera lens, 8 elements, 15.88 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 15.88 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.55868, 2.858, (1.51633, 64.14)),  # 1
    (-82.82219, 0.155, None),
    (10.81899, 3.634, (1.48749, 70.24)),
    (5.8572, 5.16, None),
    (-7.29362, 0.804, (1.52249, 59.83)),  # 5
    (16.99499, 0.791, None),
    (0.0, 3.075, (1.71299, 53.87)),
    (-11.29784, 1.5, None),
    (0.0, 1.822, None),  # 9: stop
    (-240.00265, 3.396, (1.62041, 60.29)),  # 10
    (-8.1992, 3.088, (1.84666, 23.78)),
    (-11.62639, 0.1, None),
    (18.03886, 0.81, (1.64769, 33.79)),
    (8.75382, 3.242, (1.497, 81.54)),
    (-239.97701, 14.835, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.895, None),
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
