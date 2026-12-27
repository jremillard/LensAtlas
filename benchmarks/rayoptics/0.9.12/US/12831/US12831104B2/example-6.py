"""US12831104B2/example-6: camera lens, 16 elements, 79.983 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 79.983 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (110.5878, 4.985, (1.963, 24.11)),  # 1
    (283.6905, 0.1, None),
    (63.6059, 4.396, (2.0033, 28.27)),
    (89.9017, 3.0, None),
    (80.0, 5.55, (1.6935, 53.2)),  # 5
    (383.6873, 1.2, (1.8929, 20.36)),
    (84.9195, 5.586, None),
    (48.6443, 1.0, (1.8467, 23.78)),
    (28.2642, 0.248, None),
    (28.4061, 10.976, (1.497, 81.61)),  # 10
    (231.2679, 2.922, None),
    (0.0, 1.3, None),  # 12: stop
    (267.2771, 1.5, (1.623, 58.16)),
    (36.6616, 3.0, (1.859, 22.73)),
    (35.7069, 18.706, None),  # 15
    (-36.0649, 1.0, (1.738, 32.33)),
    (92.6451, 8.19, (1.7725, 49.62)),
    (-48.8133, 0.1, None),
    (64.0592, 4.832, (1.7725, 49.6)),
    (306.986, 1.122, None),  # 20
    (88.0545, 5.785, (1.9229, 20.88)),
    (-184.9624, 1.3, None),
    (140.5931, 1.505, (1.691, 54.82)),
    (48.6168, 8.887, None),
    (83.3736, 11.265, (1.8515, 40.78)),  # 25
    (-30.3564, 1.0, (1.8081, 22.74)),
    (-217.6682, 3.835, None),
    (-42.0504, 1.0, (1.7783, 23.91)),
    (-2185.7734, 10.111, None),
    (0.0, 1.6, (1.5168, 63.88)),  # 30
    (0.0, 1.002296, None),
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
