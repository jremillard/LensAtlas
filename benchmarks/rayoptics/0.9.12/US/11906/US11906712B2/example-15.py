"""US11906712B2/example-15: wide-angle lens, 8 elements, 0.323 mm, f/3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 12
EPD = 0.323 / 3.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.071, 0.45, (1.883, 40.7)),  # 1
    (1.313, 1.363, None),
    (-48.229, 0.3, (1.883, 40.7)),
    (1.823, 0.399, None),
    (0.0, 2.06, (1.883, 40.7)),  # 5
    (0.0, 3.24, (1.883, 40.7)),
    (0.0, 2.63, (1.883, 40.7)),
    (0.0, 0.05, None),
    (2.385, 0.4, (1.883, 40.7)),
    (0.995, 0.6, (1.6477, 33.8)),  # 10
    (-3.569, 0.05, None),
    (0.0, 0.05, None),  # 12: stop
    (1.254, 0.47, (1.9229, 18.9)),
    (0.71, 0.647, (1.4387, 94.9)),
    (-1.313, 0.147, None),  # 15
    (-2.568, 0.4, (2.0033, 28.3)),
    (0.837, 1.188, (1.883, 40.7)),
    (-1.606, 0.4, None),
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
