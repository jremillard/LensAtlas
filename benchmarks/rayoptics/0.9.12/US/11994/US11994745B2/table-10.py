"""US11994745B2/table-10: camera lens, 9 elements, 50 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 50 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.968, 2.938, (1.8081, 22.76)),  # 1
    (38.031, 0.1, None),
    (18.456, 6.8, (1.5503, 75.5)),
    (-160.456, 0.997, None),
    (-137.028, 1.012, (1.5174, 52.15)),  # 5
    (12.474, 4.895, None),
    (0.0, 4.0, None),  # 7: stop
    (-20.053, 1.612, (1.8548, 24.8)),
    (24.745, 5.303, (1.5503, 75.5)),
    (-39.489, 0.1, None),  # 10
    (91.863, 3.638, (1.881, 40.14)),
    (-42.288, 0.1, None),
    (18.442, 5.408, (1.5503, 75.5)),
    (-370.245, 3.968, (1.5174, 52.2)),
    (15.088, 6.342, None),  # 15
    (61.068, 2.363, (1.9459, 17.98)),
    (-250.02, 23.29, None),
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
