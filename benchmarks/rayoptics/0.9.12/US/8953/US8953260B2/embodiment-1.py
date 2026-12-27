"""US8953260B2/embodiment-1: camera lens, 7 elements, 46.33 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 46.33 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.807, 1.3, (1.87387, 28.7)),  # 1
    (16.174, 5.49, (1.7139, 53.2)),
    (60.506, 0.1, None),
    (33.39, 2.87, (1.79824, 45.1)),
    (94.571, 2.99, None),  # 5
    (-156.34, 1.2, (1.61799, 63.4)),
    (22.456, 6.81, None),
    (0.0, 12.88, None),  # 8: stop
    (34.75, 4.41, (1.83481, 42.7)),
    (-44.687, 0.5, None),  # 10
    (33.66, 2.94, (1.83481, 42.7)),
    (287.183, 1.34, None),
    (-43.649, 1.2, (1.76495, 24.9)),
    (24.24, 21.48, None),
    (0.0, 2.8, (1.51679, 64.2)),  # 15
    (0.0, 0.12, None),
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
