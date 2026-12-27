"""US8054562B2/example-11: camera lens, 6 elements, 5.89 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.89 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.2, 2.0, (1.755, 52.3)),  # 1
    (3.19, 1.15, None),
    (9.09, 2.5, (1.883, 40.8)),
    (-14.81, 0.95, None),
    (-9.89, 0.8, (1.8052, 25.4)),  # 5
    (9.89, 0.45, None),
    (0.0, 0.0, None),  # 7: stop
    (0.0, 2.9, (1.755, 52.3)),
    (-5.27, 0.15, None),
    (8.87, 3.13, (1.755, 52.3)),  # 10
    (-8.87, 1.0, None),
    (-7.13, 0.8, (1.9229, 18.9)),
    (-69.27, 2.07, None),
    (0.0, 1.2, (1.5168, 64.2)),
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
