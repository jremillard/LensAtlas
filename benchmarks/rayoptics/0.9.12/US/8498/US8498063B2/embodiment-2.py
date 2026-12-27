"""US8498063B2/embodiment-2: camera lens, 11 elements, 85.01 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 85.01 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.047, 11.039, (1.618, 63.4)),  # 1
    (-1761.28, 0.1, None),
    (46.636, 7.127, (1.8042, 46.5)),
    (104.034, 3.042, None),
    (525.858, 4.21, (1.69895, 30.1)),  # 5
    (28.829, 1.296, None),
    (32.277, 8.907, (1.497, 81.6)),
    (332.868, 3.435, None),
    (-1251.008, 3.978, (1.84666, 23.8)),
    (-65.462, 1.5, (1.744, 44.9)),  # 10
    (32.268, 14.584, None),
    (0.0, 6.913, None),  # 12: stop
    (78.628, 1.5, (1.62004, 36.3)),
    (28.442, 7.177, (1.83481, 42.7)),
    (-56.304, 0.457, None),  # 15
    (-45.501, 1.0, (1.62588, 35.7)),
    (197.169, 4.322, None),
    (182.553, 4.5, (1.834, 37.3)),
    (-48.829, 4.17, None),
    (-39.125, 1.3, (1.84666, 23.8)),  # 20
    (-233.572, 17.656, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 0.521, None),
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
