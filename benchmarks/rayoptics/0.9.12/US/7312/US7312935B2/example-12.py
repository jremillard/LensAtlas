"""US7312935B2/example-12: camera lens, 8 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.563, 4.18, (1.885, 41)),  # 1
    (67.516, 0.15, None),
    (30.259, 3.28, (1.885, 41)),
    (33.221, 1.5, None),
    (61.286, 1.8, (1.85, 23)),  # 5
    (20.538, 0.8, (1.6959, 17.7)),
    (25.113, 3.76, None),
    (59.621, 1.95, (1.8745, 33.4)),
    (114.083, 6.43, None),
    (0.0, 4.3, None),  # 10: stop
    (-91.143, 3.0, (1.885, 41)),
    (-55.759, 1.38, None),
    (-32.366, 6.21, (1.7578, 28.9)),
    (-137.166, 4.79, (1.885, 41)),
    (-39.141, 76.572902, None),  # 15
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
print(json.dumps(out))
