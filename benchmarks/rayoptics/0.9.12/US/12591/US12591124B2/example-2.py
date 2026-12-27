"""US12591124B2/example-2: camera lens, 6 elements, 200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 130.0, None),  # 1: stop
    (1828.1, 14.0, (1.4978, 82.57)),
    (-66.7, 18.0, (1.67, 47.14)),
    (-1762.8, 14.0, None),
    (139.8, 19.0, (1.5691, 71.31)),  # 5
    (-384.9, 23.0, None),
    (219.5, 20.0, (1.7552, 27.57)),
    (-438.5, 0.5, None),
    (80.2, 19.0, (1.4978, 82.57)),
    (-118.8, 20.0, (1.6541, 39.68)),  # 10
    (42.7, 103.01, None),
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
