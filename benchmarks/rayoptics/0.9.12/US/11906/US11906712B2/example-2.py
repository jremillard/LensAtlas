"""US11906712B2/example-2: wide-angle lens, 8 elements, 0.323 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 10
EPD = 0.323 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.601, 0.45, (1.883, 40.7)),  # 1
    (0.918, 0.815, None),
    (5.085, 0.3, (1.883, 40.7)),
    (1.195, 0.402, None),
    (0.0, 1.912, (1.883, 40.7)),  # 5
    (0.0, 0.1, None),
    (6.661, 0.3, (1.883, 40.7)),
    (0.842, 0.602, (1.6477, 33.8)),
    (-1.474, 0.05, None),
    (0.0, 0.05, None),  # 10: stop
    (0.995, 0.4, (1.9229, 18.9)),
    (0.597, 0.585, (1.4387, 94.9)),
    (-1.059, 0.1, None),
    (48.401, 0.4, (1.8467, 23.8)),
    (0.653, 0.657, (1.883, 40.7)),  # 15
    (-6.423, 0.274, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.03, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
