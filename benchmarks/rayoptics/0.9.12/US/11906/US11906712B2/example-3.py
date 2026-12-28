"""US11906712B2/example-3: wide-angle lens, 9 elements, 0.363 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 10
EPD = 0.363 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.106, 0.45, (1.883, 40.7)),  # 1
    (0.816, 0.822, None),
    (-3.319, 0.3, (1.883, 40.7)),
    (8.49, 0.128, None),
    (0.0, 2.9, (1.883, 40.7)),  # 5
    (0.0, 0.1, None),
    (3.264, 0.3, (1.883, 40.7)),
    (1.01, 0.565, (1.7847, 25.7)),
    (-3.855, 0.05, None),
    (0.0, 0.05, None),  # 10: stop
    (1.641, 0.4, (1.9229, 18.9)),
    (0.783, 0.605, (1.4387, 94.9)),
    (-1.767, 0.1, None),
    (3.566, 0.672, (1.883, 40.7)),
    (-0.887, 0.4, (1.7618, 26.5)),  # 15
    (1.175, 0.138, None),
    (2.116, 0.677, (1.883, 40.7)),
    (-1.728, 0.3, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.03, None),  # 20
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
