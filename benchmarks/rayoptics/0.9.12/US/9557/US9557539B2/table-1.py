"""US9557539B2/table-1: camera lens, 10 elements, 18 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 18 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.279, 1.0, (1.497, 81.6)),  # 1
    (12.089, 5.404, None),
    (19.009, 3.287, (1.72916, 54.7)),
    (-34.417, 0.1, None),
    (13.573, 2.073, (1.816, 46.6)),  # 5
    (19.915, 1.786, None),
    (-52.24, 1.0, (1.6134, 44.3)),
    (8.724, 3.221, None),
    (-8.863, 1.0, (1.6134, 44.3)),
    (24.506, 2.789, (1.497, 81.6)),  # 10
    (-13.22, 0.1, None),
    (60.224, 2.568, (1.43875, 95)),
    (-13.295, 0.1, None),
    (32.652, 2.485, (1.43875, 95)),
    (-21.88, 1.8, None),  # 15
    (0.0, 2.2, None),  # 16: stop
    (51.961, 1.0, (1.65412, 39.7)),
    (15.785, 0.859, None),
    (19.813, 2.618, (1.7725, 49.6)),
    (348.818, 13.259, None),  # 20
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 1.000865, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
