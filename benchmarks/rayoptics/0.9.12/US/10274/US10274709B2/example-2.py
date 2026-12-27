"""US10274709B2/example-2: camera lens, 14 elements, 116.376 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 116.376 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (79.42973, 4.875, (1.48749, 70.24)),  # 1
    (-298.93495, 0.15, None),
    (43.41839, 6.497, (1.497, 81.54)),
    (-173.72597, 1.3, (1.834, 37.34)),
    (39.06282, 0.611, None),  # 5
    (47.72468, 4.125, (1.83481, 42.72)),
    (6463.72415, 3.083, None),
    (-168.71659, 1.3, (1.83481, 42.72)),
    (32.58873, 4.238, None),
    (-87.82021, 1.31, (1.72047, 34.71)),  # 10
    (32.07308, 5.5, (2.0509, 26.94)),
    (-162.87433, 20.468, None),
    (0.0, 2.0, None),  # 13: stop
    (100.10881, 6.3, (1.497, 81.54)),
    (-36.89167, 1.3, (1.79952, 42.22)),  # 15
    (-66.08724, 24.493, None),
    (-114.07498, 2.724, (1.673, 38.15)),
    (-49.80311, 1.5, None),
    (160.27256, 4.544, (1.497, 81.54)),
    (-43.82194, 1.3, (1.69895, 30.13)),  # 20
    (-146.95847, 27.749, None),
    (-48.96668, 1.31, (1.816, 46.62)),
    (35.07179, 6.25, (1.834, 37.16)),
    (-821.51397, 35.828, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.024, None),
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
