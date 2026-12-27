"""US9851530B2/example-6: telephoto lens, 12 elements, 34.86 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 34.86 / 1.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.71086, 3.011, (1.72916, 54.68)),  # 1
    (-178.68742, 0.1, None),
    (20.36708, 1.299, (1.80518, 25.42)),
    (12.43284, 1.405, None),
    (12.75924, 4.746, (1.89286, 20.36)),  # 5
    (13.6299, 2.41, None),
    (-43.19334, 1.0, (1.84666, 23.78)),
    (34.42592, 4.812, None),
    (-11.47912, 2.218, (1.84666, 23.78)),
    (-34.33029, 5.664, (1.755, 52.32)),  # 10
    (-16.03634, 0.1, None),
    (341.10278, 2.22, (2.00272, 19.32)),
    (-63.8769, 4.349, None),
    (0.0, 10.59, None),  # 14: stop
    (30.24931, 5.76, (1.497, 81.61)),  # 15
    (-38.2761, 1.32, (1.9165, 31.6)),
    (-76.84832, 16.21, None),
    (23.06722, 2.875, (1.9165, 31.6)),
    (13.26606, 4.977, (1.497, 81.54)),
    (40.41625, 2.0, None),  # 20
    (24.86707, 3.0, (1.51633, 64.14)),
    (123.95097, 2.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 7.518, None),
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
