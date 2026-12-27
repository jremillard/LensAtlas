"""US8054562B2/example-10: camera lens, 6 elements, 5.83 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.83 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.64, 2.0, (1.755, 52.3)),  # 1
    (3.17, 1.24, None),
    (7.24, 2.6, (1.8348, 42.7)),
    (-11.19, 0.6, None),
    (-6.95, 0.8, (1.7618, 26.5)),  # 5
    (6.95, 0.35, None),
    (0.0, 0.1, None),  # 7: stop
    (17.96, 2.8, (1.755, 52.3)),
    (-5.34, 0.1, None),
    (10.26, 3.5, (1.804, 46.6)),  # 10
    (-8.06, 0.99, None),
    (-6.04, 0.8, (1.9229, 18.9)),
    (-69.44, 1.69, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 15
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
