"""US7787196B2/example-3: camera lens, 6 elements, 12.3 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 12.3 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.2, 2.54, (1.713, 53.9)),  # 1
    (20.0, 0.3, None),
    (0.0, 0.5, None),  # 3: stop
    (-12.19, 0.88, (1.7174, 29.5)),
    (6.02, 3.4, (1.713, 53.9)),  # 5
    (-12.97, 0.14, None),
    (15.96, 1.7, (1.8348, 42.7)),
    (-56.16, 1.46, None),
    (-4.67, 0.91, (1.6129, 37)),
    (-14.47, 0.66, (1.5168, 64.2)),  # 10
    (-16.29, 2.16, None),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
