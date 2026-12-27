"""US11048068B2/example-3: camera lens, 17 elements, 390 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 390 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (219.712, 14.09, (1.6968, 56.5)),  # 1
    (-22250.462, 90.03, None),
    (97.765, 17.06, (1.437, 95.1)),
    (-358.054, 3.17, (1.738, 32.3)),
    (78.272, 0.5, None),  # 5
    (72.132, 13.13, (1.43387, 95.1)),
    (447.067, 52.45, None),
    (0.0, 1.25, None),  # 8: stop
    (68.523, 9.59, (2.00272, 19.3)),
    (-1500.656, 1.5, (2.00069, 25.5)),  # 10
    (53.294, 31.49, None),
    (65.142, 1.5, (2.00272, 19.3)),
    (53.418, 5.96, (1.65844, 50.9)),
    (472.766, 2.5, None),
    (201.708, 2.83, (2.00272, 19.3)),  # 15
    (-495.946, 1.35, (1.7725, 49.6)),
    (68.571, 2.97, None),
    (-122.374, 1.31, (1.53775, 74.7)),
    (177.165, 7.4, None),
    (-284.467, 7.64, (1.54072, 47.2)),  # 20
    (-24.365, 1.42, (1.67, 57.3)),
    (133.379, 7.27, None),
    (135.474, 12.39, (1.85026, 32.3)),
    (-30.486, 1.55, (2.00272, 19.3)),
    (-48.631, 27.91, None),  # 25
    (-40.218, 1.67, (2.00069, 25.5)),
    (-510.475, 0.8, None),
    (66.206, 8.64, (1.51633, 64.1)),
    (-107.458, 30.61, None),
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
