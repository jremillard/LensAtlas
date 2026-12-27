"""US11280987B2/example-10: zoom lens, 28 elements, 9.935 to 401.719 mm, f/2.06 to 3.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, d10, d12, d17, d22, d27
    1: (9.935, 2.06, 1.2, 1.51, 1.377, 127.032, 4.295),
    2: (216.686, 2.07, 17.357, 103.557, 2.191, 4.658, 7.651),
    3: (401.719, 3.83, 15.084, 113.125, 2.106, 3.951, 1.149),
}


def rows(d10, d12, d17, d22, d27):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1112.31358, 3.0, (1.804, 46.53)),  # 1
        (138.70487, 1.5, None),
        (142.29344, 15.0, (1.43387, 95.18)),
        (-793.52276, 9.765, None),
        (252.12434, 8.839, (1.43387, 95.18)),  # 5
        (-1088.63232, 0.12, None),
        (165.45724, 7.857, (1.43875, 94.66)),
        (595.84702, 0.12, None),
        (126.15495, 14.55, (1.43387, 95.18)),
        (-957.0881, d10, None),  # 10
        (-31924.37566, 2.55, (1.497, 81.54)),
        (632.53207, d12, None),
        (1795.94456, 1.1, (1.91082, 35.25)),
        (26.73843, 5.687, None),
        (-75.4934, 2.481, (1.89286, 20.36)),  # 15
        (-38.22279, 0.96, (1.89415, 38.42)),
        (140.08284, d17, None),
        (132.80019, 1.2, (1.9, 20)),
        (153.34406, 0.12, None),
        (52.2223, 8.316, (1.83084, 24.78)),  # 20
        (-34.18124, 0.96, (1.91082, 35.25)),
        (176.54073, d22, None),
        (-138.75625, 4.212, (1.89999, 20)),
        (-32.00449, 0.97, (1.89826, 38.17)),
        (450.63241, 3.659, None),  # 25
        (-36.12835, 1.002, (1.73016, 55.44)),
        (-172.61419, d27, None),
        (0.0, 2.393, None),  # 28: stop
        (-243.93845, 5.572, (1.7066, 57.7)),
        (-42.28676, 0.12, None),  # 30
        (90.64895, 6.358, (1.56414, 73.47)),
        (-95.77892, 0.12, None),
        (138.0263, 5.831, (1.72345, 56.33)),
        (-207.08771, 0.12, None),
        (105.15705, 7.048, (1.58131, 70.57)),  # 35
        (-60.5811, 1.28, (1.89768, 20.12)),
        (930.1693, 15.374, None),
        (-62.95901, 1.0, (1.879, 40.1)),
        (74.91231, 1.758, None),
        (38.87392, 3.534, (1.9, 20)),  # 40
        (58.11236, 54.178, None),
        (227.4945, 3.56, (1.78471, 26.42)),
        (-82.15633, 1.0, None),
        (66.48865, 1.222, (1.88793, 38.23)),
        (25.26214, 5.91, (1.6327, 63.74)),  # 45
        (199.49757, 1.0, None),
        (-415.64898, 6.392, (1.48749, 70.24)),
        (-23.20872, 1.494, (1.85573, 42.4)),
        (-167.505, 2.693, None),
        (95.77775, 6.19, (1.48749, 70.24)),  # 50
        (-36.61146, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 11.848, None),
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
