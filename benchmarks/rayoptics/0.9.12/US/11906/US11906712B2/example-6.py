"""US11906712B2/example-6: wide-angle lens, 8 elements, 0.325 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 10
EPD = 0.325 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.281, 0.45, (1.883, 40.7)),  # 1
    (0.82, 0.782, None),
    (10.015, 0.3, (1.883, 40.7)),
    (1.209, 0.247, None),
    (0.0, 1.739, (1.883, 40.7)),  # 5
    (0.0, 0.1, None),
    (2.762, 0.3, (1.883, 40.7)),
    (0.581, 0.564, (1.6727, 32.1)),
    (-1.2, 0.05, None),
    (0.0, 0.05, None),  # 10: stop
    (-7.912, 0.4, (1.9229, 18.9)),
    (-6.491, 0.539, (1.4387, 94.9)),
    (-1.353, 0.1, None),
    (14.435, 0.4, (1.9229, 18.9)),
    (0.774, 0.667, (1.883, 40.7)),  # 15
    (-2.354, 0.05, None),
    (0.0, 1.2, (1.883, 40.7)),
    (0.0, 0.1, None),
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
