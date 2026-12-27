"""US9470873B2/example-2: camera lens, 15 elements, 1 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1 / 1.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.37287, 0.1793, (1.83481, 42.73)),  # 1
    (-46.72174, 0.0069, None),
    (1.58542, 0.076, (1.497, 81.54)),
    (0.72283, 0.3232, None),
    (-2.5994, 0.0518, (1.84661, 23.78)),  # 5
    (1.13076, 0.321, None),
    (-2.75548, 0.2671, (1.90366, 31.32)),
    (-1.5287, 0.1449, None),
    (1.33416, 0.1899, (1.90366, 31.32)),
    (19.39212, 0.2145, None),  # 10
    (-4.61895, 0.0518, (1.54814, 45.79)),
    (1.84686, 0.1191, None),
    (-1.38631, 0.0518, (1.90366, 31.32)),
    (-4.19589, 0.104, (1.497, 81.54)),
    (-1.49515, 0.0069, None),  # 15
    (-24.7822, 0.0579, (1.71299, 53.87)),
    (-4.06038, 0.0967, (1.84661, 23.78)),
    (-1.78008, 0.0794, None),
    (0.0, 0.2305, None),  # 19: stop
    (2.99508, 0.1082, (1.804, 46.57)),  # 20
    (-7.65353, 0.17, None),
    (5.54483, 0.0414, (1.62588, 35.7)),
    (1.07242, 0.067, None),
    (2.88794, 0.335, (1.497, 81.54)),
    (-0.63308, 0.0622, (1.84661, 23.78)),  # 25
    (-1.49754, 0.3705, None),
    (24.94631, 0.2107, (1.71299, 53.87)),
    (-1.462, 0.8781, None),
    (0.0, 0.0794, (1.51633, 64.14)),
    (0.0, 0.2622, None),  # 30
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
