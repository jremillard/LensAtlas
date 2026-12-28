"""US11906712B2/example-8: wide-angle lens, 8 elements, 0.341 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 10
EPD = 0.341 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.109, 0.45, (1.883, 40.7)),  # 1
    (1.153, 0.697, None),
    (3.094, 0.3, (1.883, 40.7)),
    (0.83, 0.439, None),
    (0.0, 2.299, (1.883, 40.7)),  # 5
    (0.0, 0.092, None),
    (2.778, 0.3, (1.883, 40.7)),
    (1.087, 0.569, (1.7552, 27.5)),
    (-2.058, 0.233, None),
    (0.0, 0.05, None),  # 10: stop
    (1.451, 0.4, (1.9229, 18.9)),
    (0.555, 0.621, (1.4387, 94.9)),
    (-1.0, 0.1, None),
    (-6.761, 0.4, (1.9229, 18.9)),
    (2.698, 0.71, (1.883, 40.7)),  # 15
    (-1.255, 0.5, None),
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
