"""US10401593B2/example-6: camera lens, 9 elements, 16.431 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.431 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.97894, 2.625, (1.755, 52.32)),  # 1
    (12.82399, 2.754, None),
    (0.0, 2.3, (1.51742, 52.43)),
    (13.39073, 5.269, None),
    (25.27066, 4.5, (1.816, 46.62)),  # 5
    (-14.39894, 2.46, (1.57489, 40.96)),
    (-108.94931, 8.5, None),
    (0.0, 1.0, None),  # 8: stop
    (11.65838, 3.9, (1.83189, 44.81)),
    (49.28826, 0.5, None),  # 10
    (0.0, 1.0, (1.69953, 30.03)),
    (9.32185, 1.95, None),
    (0.0, 5.055, (1.72095, 55.45)),
    (-8.1, 1.838, (2.00069, 25.46)),
    (-18.31879, 1.147, None),  # 15
    (59.37308, 2.3, (1.95375, 32.32)),
    (-59.37308, 5.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 8.175, None),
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
