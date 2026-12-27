"""US12287466B2/example-3: zoom lens, 24 elements, 49.91 to 199.64 mm, f/3.33 to 3.54. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d13, d15, d23, d28
    1: (49.91, 3.33, 1.186, 1.2, 4.739, 65.445),
    2: (199.64, 3.54, 45.043, 1.039, 23.95, 2.538),
}


def rows(d13, d15, d23, d28):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (257.7388, 2.1, (1.48749, 70.24)),  # 1
        (57.7359, 1.599, None),
        (58.2204, 4.879, (1.85, 24.08)),
        (98.1193, 7.128, None),
        (-175.7033, 2.0, (1.8515, 40.78)),  # 5
        (237.8422, 1.676, None),
        (332.3559, 6.322, (1.59263, 68.66)),
        (-115.315, 13.336, None),
        (101.4075, 2.2, (1.85, 23.15)),
        (56.7223, 9.961, (1.43875, 94.66)),  # 10
        (4059.104, 0.121, None),
        (68.5899, 6.855, (1.6882, 57.09)),
        (348.7493, d13, None),
        (116.0851, 2.849, (1.53014, 75.91)),
        (-2628.0588, d15, None),  # 15
        (117.6595, 3.979, (1.5189, 51.46)),
        (-109.5016, 1.2, (1.88661, 28.4)),
        (40.8133, 5.171, None),
        (-80.9842, 1.2, (1.43875, 94.66)),
        (117.1014, 0.12, None),  # 20
        (67.5604, 5.583, (1.85, 23.78)),
        (-66.5919, 1.21, (1.75334, 52.67)),
        (-218.4409, d23, None),
        (-80.9413, 1.01, (1.80679, 32.19)),
        (31.1981, 4.568, (1.89861, 21.06)),  # 25
        (473.7516, 0.391, None),
        (-772.7982, 1.0, (1.9, 28.3)),
        (129.84, d28, None),
        (0.0, 2.0, None),  # 29: stop
        (60.531, 3.246, (1.83207, 44.79)),  # 30
        (-548.479, 0.12, None),
        (32.6248, 7.996, (1.43875, 94.66)),
        (-33.8852, 1.2, (1.936, 26.3)),
        (125.0269, 7.771, None),
        (342.464, 3.859, (1.84667, 23.79)),  # 35
        (-43.1438, 5.109, None),
        (27.5036, 3.145, (1.65172, 36.46)),
        (199.1497, 1.2, (1.95375, 32.32)),
        (21.0529, 0.884, None),
        (27.5074, 2.316, (1.61199, 54.54)),  # 40
        (52.1133, 12.532, None),
        (-20.7164, 1.201, (1.72667, 55.17)),
        (-40.3501, 5.0, None),
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 29.747, None),  # 45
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
