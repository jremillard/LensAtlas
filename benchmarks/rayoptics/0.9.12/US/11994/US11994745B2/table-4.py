"""US11994745B2/table-4: camera lens, 11 elements, 25.01 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 25.01 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-87.554, 1.2, (1.801, 34.97)),  # 1
    (27.045, 9.108, None),
    (46.478, 6.975, (1.72, 46.02)),
    (-39.323, 4.43, None),
    (25.549, 2.901, (1.859, 22.73)),  # 5
    (39.096, 0.732, None),
    (20.221, 6.593, (1.497, 81.54)),
    (-46.742, 1.0, (1.6134, 44.27)),
    (13.281, 4.92, None),
    (0.0, 5.989, None),  # 10: stop
    (-14.797, 1.0, (1.8548, 24.8)),
    (43.598, 4.863, (1.497, 81.54)),
    (-16.653, 0.15, None),
    (45.138, 4.288, (1.9053, 35.04)),
    (-31.266, 0.3, None),  # 15
    (18.547, 6.064, (1.4388, 94.94)),
    (-18.547, 1.0, (1.5174, 52.2)),
    (13.996, 3.957, None),
    (36.605, 2.743, (1.744, 44.79)),
    (235.499, 14.814, None),  # 20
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
