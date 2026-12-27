"""US8953260B2/embodiment-3: camera lens, 7 elements, 50.02 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 50.02 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.922, 1.0, (1.83208, 22.9)),  # 1
    (22.33, 0.48, None),
    (23.306, 5.89, (1.763917, 47.9)),
    (-368.292, 0.1, None),
    (20.718, 3.94, (1.487, 70.5)),  # 5
    (29.56, 4.15, None),
    (-137.854, 1.0, (1.617998, 63.4)),
    (18.699, 6.32, None),
    (0.0, 11.2, None),  # 9: stop
    (56.437, 3.47, (1.774319, 70)),  # 10
    (-44.083, 0.1, None),
    (98.217, 2.92, (1.812801, 44.1)),
    (-52.506, 3.03, None),
    (-33.398, 1.0, (1.786907, 24.2)),
    (69.168, 21.21, None),  # 15
    (0.0, 2.8, (1.516798, 64.2)),
    (0.0, 0.12, None),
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
