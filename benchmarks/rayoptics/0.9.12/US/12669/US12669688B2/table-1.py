"""US12669688B2/table-1: camera lens, 8 elements, 16.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 16.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.992, 0.88, (1.603, 38)),  # 1
    (13.361, 1.71, None),
    (18.483, 3.84, (1.785, 44.2)),
    (-212.375, 0.3, None),
    (9.281, 5.81, (1.691, 54.8)),  # 5
    (236.409, 0.52, None),
    (0.0, 0.58, None),  # 7: stop
    (-57.688, 0.88, (1.688, 31)),
    (6.539, 0.91, None),
    (15.086, 0.88, (1.698, 30.1)),  # 10
    (8.716, 0.74, None),
    (8.938, 4.05, (1.882, 40.7)),
    (-14.313, 0.82, None),
    (-8.645, 0.88, (1.698, 30.1)),
    (8.645, 0.59, None),  # 15
    (10.94, 4.12, (1.882, 40.7)),
    (-16.676, 3.0163, None),
    (0.0, 0.4, (1.523, 54.4)),
    (0.0, 0.125, None),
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
