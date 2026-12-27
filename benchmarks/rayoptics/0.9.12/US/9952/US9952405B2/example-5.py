"""US9952405B2/example-5: camera lens, 10 elements, 66.37 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 66.37 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.9275, 4.55, (1.83481, 42.72)),  # 1
    (67.282, 0.21, None),
    (23.2448, 4.66, (1.51633, 64.14)),
    (122.346, 0.0385, None),
    (109.3991, 0.84, (1.64109, 34.21)),  # 5
    (15.9165, 8.82, None),
    (0.0, 9.7, None),  # 7: stop
    (-18.6461, 2.94, (1.64279, 64.42)),
    (-12.7467, 1.27, (1.5927, 35.31)),
    (-66.6677, 0.21, None),  # 10
    (-54.4539, 3.36, (1.92119, 23.96)),
    (-35.1373, 0.42, None),
    (-201.7645, 4.04, (1.7432, 49.34)),
    (-39.9237, 1.69, None),
    (275.284, 3.79, (1.71322, 61.14)),  # 15
    (-93.3333, 2.54, (1.64007, 34.28)),
    (119.9969, 3.36, None),
    (209.9983, 2.95, (1.85001, 43)),
    (-364.216, 33.0, None),
    (0.0, 3.0, (1.5168, 64.2)),  # 20
    (0.0, 0.817, None),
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
