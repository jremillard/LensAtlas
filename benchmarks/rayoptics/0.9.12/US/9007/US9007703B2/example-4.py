"""US9007703B2/example-4: camera lens, 9 elements, 50 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 50 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.0919, 3.4, (1.805181, 25.42)),  # 1
    (78.2611, 0.8, None),
    (84.8565, 1.9, (1.698947, 30.13)),
    (18.143, 14.2, None),
    (25.7196, 7.0, (1.743997, 44.79)),  # 5
    (-26.0123, 1.5, (1.581439, 40.75)),
    (-1407.43, 2.404, None),
    (0.0, 7.2, None),  # 8: stop
    (-22.7294, 1.4, (1.72825, 28.46)),
    (31.5074, 2.0, None),  # 10
    (-38.9885, 3.1, (1.620411, 60.29)),
    (-22.728, 0.2, None),
    (47.0519, 3.7, (1.693495, 50.81)),
    (-33.123, 1.1, None),
    (-190.248, 1.6, (1.743997, 44.79)),  # 15
    (26.9892, 0.8, None),
    (28.9798, 4.7, (1.581439, 40.75)),
    (-86.9708, 38.5, None),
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
