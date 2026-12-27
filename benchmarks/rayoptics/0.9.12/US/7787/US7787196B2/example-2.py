"""US7787196B2/example-2: camera lens, 6 elements, 12 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 12 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.01, 3.0, (1.8348, 42.7)),  # 1
    (52.27, 0.21, None),
    (0.0, 0.54, None),  # 3: stop
    (-8.1, 0.85, (1.7174, 29.5)),
    (4.67, 4.06, (1.8348, 42.7)),  # 5
    (-9.65, 0.15, None),
    (14.5, 1.71, (1.8348, 42.7)),
    (106.69, 1.6, None),
    (-4.91, 0.65, (1.6129, 37)),
    (-78.58, 2.15, (1.62041, 60.3)),  # 10
    (-13.65, 3.88, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
