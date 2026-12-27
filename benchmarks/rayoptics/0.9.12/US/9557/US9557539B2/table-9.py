"""US9557539B2/table-9: camera lens, 9 elements, 20 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 20 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.963, 1.0, (1.62041, 60.3)),  # 1
    (11.203, 6.606, None),
    (14.561, 3.018, (1.7725, 49.6)),
    (-55.473, 0.1, None),
    (16.848, 2.111, (1.7725, 49.6)),  # 5
    (26.541, 1.142, None),
    (-53.663, 1.0, (1.6134, 44.3)),
    (8.768, 2.964, None),
    (-8.646, 1.0, (1.54814, 45.8)),
    (12.764, 3.301, (1.43875, 95)),  # 10
    (-9.766, 0.1, None),
    (23.472, 2.584, (1.618, 63.4)),
    (-19.071, 1.8, None),
    (0.0, 2.1, None),  # 14: stop
    (68.674, 1.0, (1.60342, 38)),  # 15
    (12.356, 2.132, None),
    (13.953, 3.008, (1.62041, 60.3)),
    (-262.977, 12.984, None),
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 0.996668, None),  # 20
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
