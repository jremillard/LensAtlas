"""US9952405B2/example-2: camera lens, 10 elements, 65.46 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 65.46 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.8182, 3.58, (1.95375, 32.32)),  # 1
    (72.8369, 0.29, None),
    (24.3719, 4.49, (1.51633, 64.14)),
    (178.2414, 0.039, None),
    (147.5914, 1.53, (1.69895, 30.13)),  # 5
    (17.1429, 8.81, None),
    (0.0, 9.29, None),  # 7: stop
    (-20.9076, 2.85, (1.59282, 68.62)),
    (-14.2322, 1.27, (1.5927, 35.31)),
    (-93.3345, 0.5, None),  # 10
    (-55.8489, 3.36, (2.001, 29.13)),
    (-35.3295, 0.42, None),
    (-959.4877, 4.21, (1.7432, 49.34)),
    (-38.52, 1.68, None),
    (0.0, 4.2, (1.72916, 54.68)),  # 15
    (-71.1866, 2.53, (1.5927, 35.31)),
    (-167.994, 5.88, None),
    (-93.3352, 4.2, (1.6727, 32.1)),
    (-247.0457, 30.0, None),
    (0.0, 3.0, (1.5168, 64.2)),  # 20
    (0.0, 1.9221, None),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
