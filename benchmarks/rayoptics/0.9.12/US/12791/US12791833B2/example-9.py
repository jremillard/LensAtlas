"""US12791833B2/example-9: camera lens, 12 elements, 8.22 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.0998, 0.9999, (1.85478, 24.8)),  # 1
    (5.1326, 1.1394, None),
    (14.3241, 1.0002, (1.8515, 40.78)),
    (5.1176, 1.3922, None),
    (-27.8278, 1.0101, (1.53172, 48.84)),  # 5
    (5.6606, 3.4601, (1.8919, 37.13)),
    (-12.3368, 0.0998, None),
    (14.8803, 0.9998, (1.56732, 42.82)),
    (4.0891, 0.2963, None),
    (5.5237, 1.9495, (1.95375, 32.32)),  # 10
    (12.167, 1.0264, None),
    (0.0, 0.4998, None),  # 12: stop
    (28.7989, 2.2417, (1.755, 52.32)),
    (-7.8263, 0.1001, None),
    (-59.0524, 1.0001, (1.80518, 25.42)),  # 15
    (7.0041, 1.5402, None),
    (9.2035, 7.1204, (1.43875, 94.66)),
    (-5.0594, 0.7502, (1.94595, 17.98)),
    (-8.7848, 0.1001, None),
    (-23.3588, 0.7498, (1.497, 81.54)),  # 20
    (-34.3122, 0.6462, None),
    (32.3761, 2.7987, (1.94595, 17.98)),
    (-28.8505, 0.0, None),
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 3.8354, None),  # 25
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
