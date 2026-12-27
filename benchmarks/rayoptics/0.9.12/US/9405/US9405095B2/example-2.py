"""US9405095B2/example-2: camera lens, 9 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106.14408, 10.9, (1.7725, 49.6)),  # 1
    (1296.19109, 8.489, None),
    (48.35243, 9.998, (1.80518, 25.42)),
    (56.9554, 0.267, None),
    (56.77243, 7.04, (1.618, 63.33)),  # 5
    (93.37192, 3.349, None),
    (163.36512, 2.526, (1.84666, 23.78)),
    (30.94222, 20.581, None),
    (0.0, 13.67, None),  # 9: stop
    (-26.13455, 2.098, (1.62004, 36.26)),  # 10
    (-231.89447, 9.656, (1.618, 63.33)),
    (-32.00752, 0.267, None),
    (230.31263, 5.674, (1.834, 37.16)),
    (-97.65407, 1.98, None),
    (196.10293, 9.977, (1.497, 81.54)),  # 15
    (-120.41841, 2.234, (1.8061, 33.27)),
    (-318.64193, 2.009, None),
    (0.0, 2.009, (1.90682, 21.2)),
    (0.0, 4.017, None),
    (0.0, 3.08, (1.5168, 64.2)),  # 20
    (0.0, 48.916, None),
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
