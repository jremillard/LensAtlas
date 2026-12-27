"""US12791833B2/example-7: camera lens, 12 elements, 8.32 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.32 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.1049, 1.5282, (1.8, 29.84)),  # 1
    (5.0862, 1.3486, None),
    (14.2315, 1.0216, (1.8515, 40.78)),
    (5.332, 1.3911, None),
    (-28.9136, 1.0102, (1.53172, 48.84)),  # 5
    (5.6532, 3.8739, (1.8919, 37.13)),
    (-13.815, 0.0999, None),
    (14.7104, 1.0726, (1.54814, 45.78)),
    (3.8882, 0.3796, None),
    (5.4348, 2.0933, (1.8919, 37.13)),  # 10
    (12.0792, 0.8291, None),
    (0.0, 0.5002, None),  # 12: stop
    (25.1857, 2.3148, (1.755, 52.32)),
    (-7.3626, 0.2712, None),
    (-52.0177, 0.9998, (1.78472, 25.68)),  # 15
    (7.1312, 1.3234, None),
    (9.8296, 5.26, (1.43875, 94.66)),
    (-4.8512, 0.7502, (1.89286, 20.36)),
    (-8.6635, 0.0998, None),
    (-21.2181, 0.75, (1.497, 81.54)),  # 20
    (-56.4302, 1.2573, None),
    (27.4346, 2.7409, (1.92286, 18.9)),
    (-31.4612, 1.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 3.4756, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
