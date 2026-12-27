"""US10168514B2/example-4: zoom lens, 23 elements, 18.7 to 61.71 mm, f/2.81 to 2.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d15, d23, d26
    1: (18.7, 2.81, 1.03, 30.41, 15.9),
    2: (37.4, 2.82, 29.6, 5.96, 11.78),
    3: (61.71, 2.82, 44.1, 2.23, 1.01),
}


def rows(d15, d23, d26):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.43953, 2.30062, (1.910823, 35.25)),  # 1
        (37.15737, 10.39813, None),
        (2494.32477, 2.0, (1.882997, 40.76)),
        (155.38268, 2.58417, None),
        (-2217.55646, 2.00008, (1.882997, 40.76)),  # 5
        (117.43073, 13.60065, None),
        (83.16796, 5.02071, (1.793299, 23.36)),
        (192.35258, 7.70244, None),
        (503.16683, 8.24157, (1.496999, 81.54)),
        (-95.63588, 3.95832, None),  # 10
        (101.76529, 2.20094, (1.760622, 28.79)),
        (41.97919, 14.50777, (1.53775, 74.7)),
        (-89.73156, 0.1191, None),
        (100.87282, 3.78368, (1.781034, 49.97)),
        (654.08914, d15, None),  # 15
        (201.75014, 2.00051, (1.43875, 94.66)),
        (-700.43262, 1.25032, None),
        (67.21353, 1.24795, (1.87528, 40.47)),
        (27.6811, 6.90374, None),
        (-37.48788, 1.20088, (1.496999, 81.54)),  # 20
        (35.4324, 2.07785, None),
        (39.74699, 3.62061, (1.644329, 31.99)),
        (-159.48038, d23, None),
        (-39.7185, 1.06033, (1.695602, 59.05)),
        (81.92993, 2.46222, (1.80519, 25.47)),  # 25
        (-356.56419, d26, None),
        (0.0, 1.43128, None),  # 27: stop
        (204.74212, 3.0726, (1.902, 25.26)),
        (-78.32369, 0.52736, None),
        (32.48807, 7.65784, (1.43875, 94.66)),  # 30
        (-36.14356, 1.54834, (1.903658, 31.31)),
        (302.14321, 13.04772, None),
        (-1946.84959, 3.61045, (1.80519, 25.47)),
        (-47.15069, 2.19422, None),
        (39.86874, 1.32764, (1.85478, 24.8)),  # 35
        (18.97541, 5.87293, (1.695602, 59.05)),
        (85.79223, 0.64976, None),
        (38.84014, 13.76193, (1.496999, 81.54)),
        (-29.14625, 1.25153, (2.001003, 29.13)),
        (29.56126, 19.54278, None),  # 40
        (41.38671, 6.40165, (1.531717, 48.84)),
        (-82.264, 0.0, None),
        (0.0, 2.3, (1.51633, 64.14)),
        (0.0, 19.77374, None),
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
