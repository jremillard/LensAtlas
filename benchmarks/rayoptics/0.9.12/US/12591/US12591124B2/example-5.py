"""US12591124B2/example-5: camera lens, 7 elements, 200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 170.0, None),  # 1: stop
    (231.728, 10.0, (1.456, 91.36)),
    (-87.077, 4.0, (1.6228, 57.1)),
    (463.433, 4.35, None),
    (530.86, 5.0, (1.5168, 64.14)),  # 5
    (72.31, 11.0, (1.4978, 82.57)),
    (-231.728, 93.0, None),
    (153.222, 10.0, (1.6477, 33.73)),
    (-273.21, 20.0, None),
    (66.741, 18.0, (1.5891, 61.22)),  # 10
    (-201.935, 17.0, (1.738, 32.33)),
    (38.634, 80.39, None),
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
