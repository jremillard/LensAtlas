"""US12591124B2/example-1: camera lens, 6 elements, 200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 170.0, None),  # 1: stop
    (143.588, 8.8, (1.456, 91.36)),
    (-94.993, 4.0, (1.5638, 60.71)),
    (89.827, 7.6, (1.456, 91.36)),
    (-309.677, 114.1, None),  # 5
    (116.697, 8.5, (1.6477, 33.73)),
    (-363.426, 21.0, None),
    (56.818, 9.3, (1.5725, 57.3)),
    (-208.394, 15.2, (1.738, 32.33)),
    (33.862, 67.04, None),  # 10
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
