"""US12591124B2/example-6: camera lens, 8 elements, 200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 170.0, None),  # 1: stop
    (408.401, 7.0, (1.456, 91.36)),
    (-84.103, 2.0, (1.6134, 44.27)),
    (68.057, 9.0, (1.575, 41.51)),
    (-181.483, 100.0, None),  # 5
    (98.58, 6.0, (1.456, 91.36)),
    (166.731, 5.0, (1.6134, 44.27)),
    (113.691, 9.0, (1.456, 91.36)),
    (-256.75, 11.72, None),
    (64.312, 15.0, (1.4978, 82.57)),  # 10
    (52.888, 15.2, (1.738, 32.33)),
    (33.548, 83.96, None),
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
