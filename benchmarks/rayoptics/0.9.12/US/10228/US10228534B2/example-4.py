"""US10228534B2/example-4: telephoto lens, 15 elements, 584.99 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 584.99 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (303.5, 14.27, (1.48749, 70.2)),  # 1
    (-1119.197, 125.0, None),
    (133.848, 18.28, (1.43387, 95.1)),
    (-278.409, 1.0, None),
    (-272.653, 4.45, (1.673, 38.1)),  # 5
    (341.744, 7.63, None),
    (85.208, 13.41, (1.43387, 95.1)),
    (451.394, 1.0, None),
    (68.525, 5.0, (1.51742, 52.4)),
    (52.234, 22.54, None),  # 10
    (477.269, 7.06, (1.80809, 22.8)),
    (-180.144, 2.6, (1.85025, 30.1)),
    (158.963, 51.04, None),
    (0.0, 6.99, None),  # 14: stop
    (1790.868, 1.9, (1.83481, 42.7)),  # 15
    (53.608, 8.55, (1.59522, 67.7)),
    (-120.253, 17.05, None),
    (99.47, 4.03, (1.80518, 25.4)),
    (-110.952, 1.62, (1.62299, 58.2)),
    (41.547, 4.33, None),  # 20
    (-68.903, 1.57, (1.7725, 49.6)),
    (209.179, 3.12, None),
    (99.162, 3.52, (1.738, 32.3)),
    (-277.851, 48.07, None),
    (161.753, 6.28, (1.738, 32.3)),  # 25
    (-73.339, 1.9, (1.92286, 18.9)),
    (-283.372, 93.89, None),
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
