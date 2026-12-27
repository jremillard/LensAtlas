"""US11280987B2/example-2: zoom lens, 26 elements, 9.804 to 397.062 mm, f/2.07 to 3.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d10, d12, d20, d25
    1: (9.804, 2.07, 0.148, 2.064, 113.419, 2.194),
    2: (214.029, 2.09, 12.32, 96.694, 3.405, 5.406),
    3: (397.062, 3.88, 11.532, 103.962, 1.949, 0.382),
}


def rows(d10, d12, d20, d25):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (845.23333, 3.0, (1.84376, 43.62)),  # 1
        (143.06516, 1.5, None),
        (149.82824, 14.409, (1.43387, 95.18)),
        (-608.45072, 10.004, None),
        (148.30025, 12.151, (1.43875, 94.66)),  # 5
        (-1194.91497, 0.12, None),
        (184.36077, 6.529, (1.43875, 94.66)),
        (680.73169, 0.12, None),
        (120.62369, 11.828, (1.43875, 94.66)),
        (13680.63572, d10, None),  # 10
        (654447833.873, 1.2, (1.497, 81.54)),
        (412.47031, d12, None),
        (326.14793, 1.1, (1.88631, 40.11)),
        (22.22004, 7.437, None),
        (-68.83847, 5.598, (1.89286, 20.36)),  # 15
        (-21.54509, 0.97, (1.88763, 39.24)),
        (164.96523, 0.12, None),
        (41.41399, 5.87, (1.67635, 31.77)),
        (-54.8032, 0.96, (1.90802, 35.8)),
        (233.65924, d20, None),  # 20
        (-147.22927, 4.109, (1.89999, 20)),
        (-29.5932, 0.97, (1.89494, 38.51)),
        (329.57357, 4.321, None),
        (-31.69751, 0.96, (1.80306, 47.69)),
        (-153.4755, d25, None),  # 25
        (0.0, 2.196, None),  # 26: stop
        (-219.39447, 4.073, (1.69768, 56.62)),
        (-41.95201, 0.12, None),
        (213.26336, 5.16, (1.50992, 80.31)),
        (-56.62864, 2.731, None),  # 30
        (230.89835, 2.894, (1.76797, 51.99)),
        (-137.03378, 2.432, None),
        (115.76326, 6.368, (1.497, 81.54)),
        (-53.58531, 1.35, (1.86152, 23.63)),
        (-1220.59571, 21.321, None),  # 35
        (-68.94925, 1.19, (1.883, 40.76)),
        (-136.83316, 50.0, None),
        (59.15418, 3.392, (1.816, 46.62)),
        (-166.72457, 1.0, None),
        (65.02689, 2.897, (1.89778, 24.82)),  # 40
        (-116.99313, 1.06, (1.883, 40.76)),
        (22.4267, 3.303, None),
        (25.06903, 8.672, (1.48749, 70.24)),
        (-24.58081, 0.9, (1.883, 40.76)),
        (145.18018, 0.12, None),  # 45
        (73.14752, 4.917, (1.48749, 70.24)),
        (-29.59918, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 19.758, None),  # 50
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
