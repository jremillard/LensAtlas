"""US10401593B2/example-7: camera lens, 9 elements, 16.027 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.027 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.17511, 3.2, (1.51823, 58.9)),  # 1
    (11.693, 2.5, None),
    (0.0, 1.4, (1.51742, 52.43)),
    (13.52572, 5.88, None),
    (28.52199, 4.5, (1.8515, 40.78)),  # 5
    (-12.742, 2.26, (1.6727, 32.1)),
    (-68.26887, 8.5, None),
    (0.0, 0.92, None),  # 8: stop
    (12.15069, 4.3, (1.8515, 40.78)),
    (86.04219, 0.3, None),  # 10
    (0.0, 1.5, (1.76182, 26.52)),
    (9.24776, 1.78, None),
    (481.54314, 5.29, (1.618, 63.33)),
    (-8.196, 1.41, (2.00069, 25.46)),
    (-16.34972, 1.7, None),  # 15
    (50.36544, 2.8, (1.95375, 32.32)),
    (-50.36544, 5.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 6.861, None),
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
