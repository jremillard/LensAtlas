"""US10754169B2/embodiment-1: telephoto lens, 12 elements, 133.33 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 133.33 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.363, 7.8, (1.48749, 70.2)),  # 1
    (449.97, 0.15, None),
    (52.309, 11.1, (1.497, 81.5)),
    (469.993, 0.15, None),
    (54.389, 4.78, (1.91082, 35.3)),  # 5
    (84.133, 5.53, None),
    (257.056, 2.4, (1.738, 32.3)),
    (30.548, 28.16, None),
    (84.995, 1.2, (1.673, 38.1)),
    (25.353, 6.98, (1.76385, 48.5)),  # 10
    (263.626, 2.5, None),
    (0.0, 1.5, None),  # 12: stop
    (158.284, 1.0, (1.6935, 53.2)),
    (39.128, 4.29, None),
    (-58.093, 4.89, (1.80809, 22.8)),  # 15
    (-22.336, 1.0, (1.72047, 34.7)),
    (274.565, 8.42, None),
    (144.993, 7.23, (1.58913, 61.1)),
    (-35.084, 1.2, (1.80518, 25.4)),
    (-57.695, 0.54, None),  # 20
    (99.907, 4.21, (1.804, 46.6)),
    (-1041.667, 54.0, None),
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
