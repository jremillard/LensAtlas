"""US8223439B2/example-1: camera lens, 11 elements, 15.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.5 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.5, 2.7, (1.804, 46.6)),  # 1: stop
    (18.5, 10.03, None),
    (38.354, 2.3, (1.48749, 70.2)),
    (12.731, 6.06, None),
    (-270.974, 1.2, (1.497, 81.5)),  # 5
    (24.738, 4.68, (1.8061, 33.3)),
    (-39.277, 0.5, None),
    (-42.382, 2.72, (1.53667, 48.8)),
    (-14.485, 3.03, (1.8351, 42)),
    (72.84, 6.97, None),  # 10
    (-58.118, 0.33, None),
    (30.793, 7.1, (1.6357, 35.6)),
    (-41.641, 3.34, None),
    (-250.083, 1.2, (1.834, 37.2)),
    (26.924, 4.37, (1.497, 81.5)),  # 15
    (-23.334, 0.12, None),
    (38.196, 5.75, (1.497, 81.5)),
    (-15.351, 2.1, (1.8061, 33.3)),
    (-39.005, 42.107838, None),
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
