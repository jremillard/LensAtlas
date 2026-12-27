"""US10139600B2/example-5: camera lens, 15 elements, 109.94 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 109.94 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (118.8923, 3.45, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (90.8382, 5.9804, (1.59282, 68.62)),
    (-543.6406, 0.2822, None),
    (0.0, 1.8501, (1.51742, 52.43)),  # 5
    (53.3507, 5.98, (1.883, 39.22)),
    (204.648, 1.4219, None),
    (0.0, 1.7715, (1.6398, 34.49)),
    (31.6829, 10.4552, (1.55032, 75.5)),
    (0.0, 5.9804, None),  # 10
    (0.0, 4.4967, None),  # 11: stop
    (-297.714, 3.2827, (2.1042, 17.02)),
    (-81.2978, 1.2291, (1.883, 39.22)),
    (50.0806, 17.4796, None),
    (-184.4306, 3.2308, (1.55032, 75.5)),  # 15
    (-55.0988, 1.5319, (1.68893, 31.16)),
    (-102.22, 0.1, None),
    (51.2965, 8.7496, (1.59282, 68.62)),
    (-65.7152, 1.8397, (1.76182, 26.61)),
    (83.9313, 12.9513, None),  # 20
    (115.5111, 7.0859, (1.95375, 32.32)),
    (-93.5426, 21.1712, None),
    (-41.0671, 1.5636, (1.48749, 70.24)),
    (-1241.5142, 0.92, None),
    (1931.9069, 2.9896, (1.883, 39.22)),  # 25
    (-413.8329, 19.8351, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0148, None),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
