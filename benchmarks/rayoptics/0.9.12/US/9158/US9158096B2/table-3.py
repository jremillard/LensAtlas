"""US9158096B2/table-3: camera lens, 10 elements, 44.73 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 44.73 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (75.211, 2.973, (1.48749, 70.4)),  # 1
    (-1236.44, 0.2, None),
    (32.913, 3.778, (1.497, 81.6)),
    (136.656, 0.1, None),
    (17.053, 5.349, (1.497, 81.6)),  # 5
    (88.754, 2.202, None),
    (90.994, 1.0, (1.62588, 35.7)),
    (11.932, 5.472, None),
    (13.158, 0.8, (1.83481, 42.7)),
    (8.233, 4.123, (1.7433, 49.2)),  # 10
    (57.037, 2.0, None),
    (351.022, 2.428, (1.834, 37.3)),
    (-10.127, 1.0, (1.83481, 42.7)),
    (9.386, 3.298, None),
    (0.0, 1.563, None),  # 15: stop
    (-131.531, 0.8, (1.8061, 33.3)),
    (15.708, 2.0, (1.883, 40.8)),
    (-17.006, 8.0, None),
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 2.966266, None),  # 20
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
