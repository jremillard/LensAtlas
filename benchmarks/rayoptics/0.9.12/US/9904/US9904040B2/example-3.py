"""US9904040B2/example-3: telephoto lens, 11 elements, 90 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 90 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (171.10816, 4.3, (1.53172, 48.84)),  # 1
    (-216.95802, 0.15, None),
    (50.87975, 6.0, (1.497, 81.61)),
    (0.0, 0.15, None),
    (42.08665, 6.71, (1.618, 63.33)),  # 5
    (-147.07879, 3.0, (1.7495, 35.33)),
    (41.93466, 8.3, None),
    (0.0, 3.5, None),  # 8: stop
    (-94.61489, 2.61, (1.95906, 17.47)),
    (-51.15155, 1.5, (1.65844, 50.88)),  # 10
    (37.19456, 15.5, None),
    (284.45806, 2.6, (1.497, 81.54)),
    (-87.31973, 0.1, None),
    (115.45097, 5.51, (1.83481, 42.72)),
    (-48.31101, 1.35, (1.6727, 32.1)),  # 15
    (40.98217, 10.0, None),
    (49.2122, 5.75, (1.713, 53.87)),
    (-62.20075, 7.5, None),
    (-51.68723, 1.35, (1.54814, 45.78)),
    (399.48375, 23.401, None),  # 20
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.011077, None),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
