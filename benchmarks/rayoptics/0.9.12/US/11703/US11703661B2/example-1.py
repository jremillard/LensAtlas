"""US11703661B2/example-1: telephoto lens, 17 elements, 102.15 mm, f/3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 102.15 / 3.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (180.313, 6.92, (1.6779, 55.3)),  # 1
    (-152.96, 0.15, None),
    (61.88, 5.72, (1.734, 51.5)),
    (206.744, 5.29, None),
    (-146.162, 1.8, (1.72825, 28.5)),  # 5
    (49.555, 1.6, None),
    (53.144, 4.3, (1.497, 81.5)),
    (-510.338, 0.3, None),
    (79.83, 5.32, (1.53775, 74.7)),
    (-158.221, 1.5, None),  # 10
    (-135.574, 1.4, (1.713, 53.9)),
    (37.561, 4.6, None),
    (-117.058, 1.35, (1.62299, 58.2)),
    (37.639, 3.08, (1.78472, 25.7)),
    (439.165, 28.37, None),  # 15
    (0.0, 2.14, None),
    (0.0, 0.5, None),  # 17: stop
    (108.731, 4.97, (1.6935, 50.8)),
    (-69.916, 0.5, None),
    (100.472, 5.44, (1.618, 63.3)),  # 20
    (-52.788, 1.9, (1.8515, 40.8)),
    (-100.215, 8.36, None),
    (-51.096, 1.45, (1.95375, 32.3)),
    (89.584, 8.5, None),
    (94.262, 4.52, (1.6134, 44.3)),  # 25
    (-45.409, 21.92, None),
    (197.018, 5.19, (1.717, 47.9)),
    (-33.815, 1.6, (2.001, 29.1)),
    (-309.84, 3.0, None),
    (-69.269, 1.5, (1.762, 40.1)),  # 30
    (33.742, 5.34, (2.001, 29.1)),
    (100.172, 10.0, None),
    (0.0, 1.26, (1.51633, 64)),
    (0.0, 3.95, None),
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
