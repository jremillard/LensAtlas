"""US8054562B2/example-4: camera lens, 6 elements, 8.17 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.17 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.56, 1.2, (1.5168, 64.2)),  # 1
    (4.1, 0.73, None),
    (6.34, 3.0, (1.834, 37.2)),
    (-62.45, 0.68, None),
    (0.0, 0.54, None),  # 5: stop
    (-19.5, 1.0, (1.9229, 18.9)),
    (12.89, 0.4, None),
    (-23.84, 3.05, (1.8348, 42.7)),
    (-5.88, 0.14, None),
    (9.72, 3.71, (1.8348, 42.7)),  # 10
    (-11.19, 1.5, (1.7847, 26.3)),
    (11.6, 2.66, None),
    (0.0, 1.0, (1.5168, 64.2)),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
