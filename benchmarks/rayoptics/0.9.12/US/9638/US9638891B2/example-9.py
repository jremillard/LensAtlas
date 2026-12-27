"""US9638891B2/example-9: camera lens, 8 elements, 12.028 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 12.028 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.0081, 2.226, (1.51633, 64.14)),  # 1
    (-38.26794, 0.1, None),
    (9.38414, 2.407, (1.48749, 70.24)),
    (6.04768, 5.273, None),
    (-7.60796, 1.627, (1.52249, 59.83)),  # 5
    (15.17737, 0.53, None),
    (0.0, 4.091, (1.71299, 53.87)),
    (-13.99347, 1.598, None),
    (0.0, 1.5, None),  # 9: stop
    (56.21376, 3.459, (1.71299, 53.87)),  # 10
    (-8.48644, 3.958, (1.8061, 33.27)),
    (-14.38181, 0.1, None),
    (15.57228, 2.704, (1.80518, 25.42)),
    (8.06891, 4.5, (1.497, 81.54)),
    (-78.75171, 5.0, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 7.122, None),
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
