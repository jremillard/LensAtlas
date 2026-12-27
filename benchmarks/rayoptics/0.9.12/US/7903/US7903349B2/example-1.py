"""US7903349B2/example-1: camera lens, 5 elements, 6.53 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.53 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.06, 1.0, (1.51823, 58.9)),  # 1
    (5.32, 2.96, None),
    (-90.88, 1.71, (1.83481, 42.7)),
    (-10.16, 0.2, None),
    (8.204, 3.09, (1.83481, 42.7)),  # 5
    (-30.64, 0.1, None),
    (0.0, 1.1, None),  # 7: stop
    (-22.23, 0.79, (1.92286, 18.9)),
    (5.557, 0.47, None),
    (9.699, 2.59, (1.83481, 42.7)),  # 10
    (-8.053, 7.43, None),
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
