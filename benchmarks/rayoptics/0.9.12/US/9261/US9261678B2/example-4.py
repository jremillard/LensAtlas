"""US9261678B2/example-4: camera lens, 15 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.182362, 0.4276, (1.7725, 49.6)),  # 1
    (10.586104, 0.0167, None),
    (2.412517, 0.0833, (1.618, 63.33)),
    (1.19402, 0.5554, None),
    (3.776434, 0.0833, (1.80809, 22.76)),  # 5
    (1.05518, 0.4698, None),
    (8.581916, 0.1611, (1.497, 81.54)),
    (2.15546, 0.642, None),
    (27.767899, 0.5554, (1.8061, 40.92)),
    (-0.98339, 0.0833, (1.71736, 29.52)),  # 10
    (-8.928522, 0.0167, None),
    (38.523524, 0.2277, (1.84661, 23.78)),
    (-4.432236, 0.1444, None),
    (-2.77679, 0.0833, (1.83481, 42.73)),
    (2.109248, 0.3665, (1.84139, 24.56)),  # 15
    (-3.168768, 0.3432, None),
    (0.0, 0.1583, None),  # 17: stop
    (1.273911, 0.1444, (1.51633, 64.14)),
    (1.666074, 0.5337, None),
    (3.540642, 0.1388, (1.80518, 25.42)),  # 20
    (1.139199, 0.3999, (1.497, 81.54)),
    (-3.771142, 0.0167, None),
    (19.186606, 0.4054, (1.497, 81.54)),
    (-1.162003, 0.0833, (1.80518, 25.42)),
    (-3.172618, 0.1327, None),  # 25
    (9.15374, 0.2999, (1.72342, 37.95)),
    (-3.753557, 1.3884, None),
    (0.0, 0.1277, (1.5168, 64.2)),
    (0.0, 0.3654, None),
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
