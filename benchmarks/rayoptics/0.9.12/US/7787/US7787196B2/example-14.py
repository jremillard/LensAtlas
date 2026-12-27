"""US7787196B2/example-14: camera lens, 5 elements, 15.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 15.5 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.51, 3.55, (1.755, 52.3)),  # 1
    (20.1, 0.36, None),
    (0.0, 0.5, None),  # 3: stop
    (-15.36, 0.61, (1.8467, 23.8)),
    (13.0, 3.4, (1.8348, 42.7)),  # 5
    (-15.61, 0.15, None),
    (19.84, 3.0, (1.755, 52.3)),
    (399.17, 1.99, None),
    (-4.59, 2.34, (1.5814, 40.7)),
    (-9.03, 2.42, None),  # 10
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
