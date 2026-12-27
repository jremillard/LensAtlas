"""US10139600B2/example-1: camera lens, 14 elements, 108.47 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 108.47 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (98.0201, 3.95, (1.95375, 32.32)),  # 1
    (265.8358, 0.1, None),
    (106.1474, 5.32, (1.55032, 75.5)),
    (-625.6445, 0.36, None),
    (0.0, 1.73, (1.56732, 42.81)),  # 5
    (49.383, 5.98, (1.883, 39.22)),
    (192.1886, 1.49, None),
    (0.0, 1.7, (1.6398, 34.49)),
    (30.778, 10.1, (1.55032, 75.5)),
    (0.0, 6.01, None),  # 10
    (0.0, 4.7, None),  # 11: stop
    (-380.4254, 3.07, (1.95906, 17.47)),
    (-70.629, 1.22, (1.8515, 40.78)),
    (51.2612, 18.19, None),
    (-230.3817, 5.18, (1.55032, 75.5)),  # 15
    (-39.23, 1.63, (1.68893, 31.16)),
    (-102.2608, 0.1, None),
    (48.4494, 8.75, (1.59282, 68.62)),
    (-82.654, 1.8, (1.76182, 26.61)),
    (82.654, 9.96, None),  # 20
    (119.8382, 7.04, (2.001, 29.13)),
    (-96.6341, 19.51, None),
    (-37.7586, 1.47, (1.5168, 64.21)),
    (-163.9992, 23.8566, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.0003, None),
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
