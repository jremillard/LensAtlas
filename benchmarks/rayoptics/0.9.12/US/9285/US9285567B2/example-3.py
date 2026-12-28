"""US9285567B2/example-3: wide-angle lens, 8 elements, 2.022 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 2.022 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.6095, 1.888, (1.7725, 49.6)),  # 1
    (4.9526, 3.027, None),
    (0.0, 0.8, (1.618, 63.33)),
    (3.267, 3.305, None),
    (15.97196, 3.004, (1.84666, 23.78)),  # 5
    (-15.97196, 3.0, (1.801, 34.97)),
    (-6.54736, 0.1, None),
    (0.0, 0.1, None),  # 8: stop
    (4.13306, 2.11, (1.497, 81.54)),
    (-4.13306, 0.6, (1.84666, 23.78)),  # 10
    (5.34233, 0.242, None),
    (43.66346, 2.0, (1.6223, 53.17)),
    (-5.1416, 0.1, None),
    (8.33153, 2.5, (1.72916, 54.68)),
    (0.0, 0.5, None),  # 15
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.022, None),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
print(json.dumps(out))
