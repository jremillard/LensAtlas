"""US10788653B2/example-4: telephoto lens, 6 elements, 48.471 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 48.471 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.4835, 4.241, (1.73505, 54.5)),  # 1
    (93.10077, 5.424, None),
    (0.0, 3.264, None),  # 3: stop
    (-23.89481, 3.836, (1.71553, 29.22)),
    (10.9026, 1.081, None),  # 5
    (25.69589, 3.729, (1.59522, 67.73)),
    (-23.77895, 5.928, None),
    (40.93421, 3.629, (1.85001, 41.92)),
    (-22.85744, 2.362, None),
    (-22.19668, 1.0, (1.85, 43)),  # 10
    (13.67892, 5.387, None),
    (74.35211, 4.873, (1.65733, 49.13)),
    (-13.58435, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.236, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
