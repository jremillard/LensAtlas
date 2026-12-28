"""US11906712B2/example-5: wide-angle lens, 8 elements, 0.349 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 10
EPD = 0.349 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.741, 0.45, (1.883, 40.7)),  # 1
    (0.893, 0.977, None),
    (-3.526, 0.3, (1.883, 40.7)),
    (3.26, 0.187, None),
    (0.0, 5.485, (1.5163, 64.1)),  # 5
    (0.0, 0.1, None),
    (2.243, 0.3, (1.883, 40.7)),
    (0.907, 0.617, (1.6989, 30.1)),
    (-3.122, 0.05, None),
    (0.0, 0.05, None),  # 10: stop
    (1.356, 0.4, (1.9229, 18.9)),
    (0.614, 1.2, (1.4387, 94.9)),
    (-0.887, 0.1, None),
    (76.731, 0.4, (1.883, 40.7)),
    (0.685, 1.322, (1.4875, 70.2)),  # 15
    (-1.19, 0.1, None),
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
