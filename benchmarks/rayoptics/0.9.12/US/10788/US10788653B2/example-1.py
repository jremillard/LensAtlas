"""US10788653B2/example-1: camera lens, 11 elements, 36.013 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 36.013 / 2.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.89274, 3.435, (1.51999, 64.23)),  # 1
    (-91.36596, 0.2, None),
    (19.964, 2.476, (1.79585, 25.21)),
    (31.99641, 1.01, (1.51999, 64.23)),
    (11.53491, 7.781, None),  # 5
    (0.0, 5.177, None),  # 6: stop
    (-11.2727, 3.731, (1.73379, 31.54)),
    (151.21396, 6.01, (1.53775, 74.7)),
    (-17.96795, 0.2, None),
    (-91.95969, 3.453, (1.59522, 67.73)),  # 10
    (-20.4859, 0.2, None),
    (79.82503, 2.601, (1.71152, 55.92)),
    (-85.68681, 0.2, None),
    (28.17225, 2.632, (1.68207, 57.4)),
    (86.89963, 3.083, None),  # 15
    (109.40601, 1.0, (1.84999, 28.91)),
    (15.10055, 4.914, None),
    (77.82159, 6.0, (1.85001, 22.5)),
    (-84.59731, 8.155, None),
    (-23.53324, 6.0, (1.68437, 38.46)),  # 20
    (-18.19205, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 6.105, None),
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
