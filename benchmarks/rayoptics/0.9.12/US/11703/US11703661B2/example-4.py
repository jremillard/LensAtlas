"""US11703661B2/example-4: telephoto lens, 17 elements, 100.56 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 100.56 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (169.301, 6.92, (1.6779, 55.3)),  # 1
    (-140.449, 0.15, None),
    (60.069, 3.9, (1.734, 51.5)),
    (179.181, 5.61, None),
    (-123.023, 1.8, (1.72825, 28.5)),  # 5
    (47.91, 1.6, None),
    (48.252, 4.73, (1.497, 81.5)),
    (-245.435, 0.3, None),
    (106.865, 3.24, (1.53775, 74.7)),
    (-160.965, 1.5, None),  # 10
    (-138.673, 1.4, (1.713, 53.9)),
    (38.647, 4.6, None),
    (-108.055, 1.35, (1.62299, 58.2)),
    (38.261, 3.87, (1.78472, 25.7)),
    (1725.722, 28.5, None),  # 15
    (0.0, 2.14, None),
    (0.0, 0.5, None),  # 17: stop
    (101.45, 4.54, (1.6935, 50.8)),
    (-74.783, 0.5, None),
    (113.453, 5.08, (1.618, 63.3)),  # 20
    (-45.503, 1.9, (1.8515, 40.8)),
    (-87.568, 8.27, None),
    (-54.351, 1.45, (1.95375, 32.3)),
    (112.373, 10.01, None),
    (118.615, 4.17, (1.6134, 44.3)),  # 25
    (-48.941, 23.1, None),
    (265.014, 5.14, (1.717, 47.9)),
    (-33.444, 1.6, (2.001, 29.1)),
    (-309.84, 3.0, None),
    (-59.951, 1.5, (1.762, 40.1)),  # 30
    (34.818, 4.21, (2.001, 29.1)),
    (121.9, 10.0, None),
    (0.0, 1.26, (1.51633, 64)),
    (0.0, 4.43, None),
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
