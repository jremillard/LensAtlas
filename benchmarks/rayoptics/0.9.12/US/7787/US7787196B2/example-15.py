"""US7787196B2/example-15: camera lens, 5 elements, 12 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 12 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.67, 2.72, (1.8348, 42.7)),  # 1
    (29.32, 0.3, None),
    (0.0, 0.5, None),  # 3: stop
    (-10.05, 1.48, (1.7174, 29.5)),
    (4.15, 3.4, (1.8348, 42.7)),  # 5
    (-11.65, 0.14, None),
    (19.26, 1.7, (1.8348, 42.7)),
    (-96.81, 1.34, None),
    (-4.46, 2.65, (1.6129, 37)),
    (-10.98, 2.28, None),  # 10
    (0.0, 0.9, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
)
print(json.dumps(out))
