"""US9904040B2/example-6: telephoto lens, 11 elements, 87.463 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 87.463 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (134.54219, 4.55, (1.51633, 64.14)),  # 1
    (-308.4824, 0.52, None),
    (57.11452, 6.05, (1.497, 81.61)),
    (0.0, 0.18, None),
    (54.95203, 7.01, (1.59522, 67.73)),  # 5
    (-138.92, 3.0, (1.7495, 35.33)),
    (65.12954, 6.029, None),
    (0.0, 0.2, (1.53, 56)),
    (0.0, 1.821, None),
    (0.0, 4.6, None),  # 10: stop
    (-99.96703, 2.61, (1.92286, 18.9)),
    (-53.995, 1.49, (1.63854, 55.38)),
    (38.38332, 18.753, None),
    (-299.93361, 2.8, (1.59522, 67.73)),
    (-65.51447, 0.25, None),  # 15
    (65.03027, 6.51, (1.83481, 42.72)),
    (-43.003, 1.35, (1.6727, 32.1)),
    (33.7544, 9.18, None),
    (39.82254, 6.4, (1.713, 53.87)),
    (-107.03524, 5.75, None),  # 20
    (-75.1706, 1.35, (1.51742, 52.43)),
    (75.1706, 20.784, None),
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.117049, None),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
