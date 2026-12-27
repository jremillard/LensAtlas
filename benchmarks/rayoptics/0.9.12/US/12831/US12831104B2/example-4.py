"""US12831104B2/example-4: camera lens, 13 elements, 84.453 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 84.453 / 1.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.2143, 10.224, (1.8929, 20.36)),  # 1
    (453.036, 0.1, None),
    (54.5976, 9.054, (1.5503, 75.49)),
    (258.6524, 1.0, (1.7283, 28.46)),
    (39.1638, 1.66, None),  # 5
    (45.1558, 12.609, (1.5928, 68.62)),
    (-100.3906, 1.0, (1.9229, 20.88)),
    (119.0758, 4.0, None),
    (0.0, 2.0, None),  # 9: stop
    (361.2899, 1.0, (1.553, 55.07)),  # 10
    (47.0735, 21.625, None),
    (-36.425, 1.3, (1.6398, 34.47)),
    (-49.6895, 0.1, None),
    (-131.6092, 5.891, (1.7292, 54.67)),
    (-54.7849, 0.1, None),  # 15
    (50.6772, 14.609, (1.7725, 49.6)),
    (-230.5704, 2.0, None),
    (113.4024, 1.0, (1.8081, 22.74)),
    (52.3424, 9.109, None),
    (89.2568, 1.0, (1.9229, 20.88)),  # 20
    (36.4463, 0.1, None),
    (36.3836, 9.726, (1.9591, 17.47)),
    (183.6004, 8.074, None),
    (-38.1283, 1.0, (1.7408, 27.79)),
    (-98.0949, 9.13, None),  # 25
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 1.009333, None),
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
