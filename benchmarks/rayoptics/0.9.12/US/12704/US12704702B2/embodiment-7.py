"""US12704702B2/embodiment-7: zoom lens, 24 elements, 154.5 to 582 mm, f/5.15 to 6.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d8, d13, d27, d32, d35, d39
    1: (154.5, 5.15, 1.8, 6.58, 95.54, 2.79, 2.1, 4.05, 14.69),
    2: (300.0, 5.7, 23.69, 16.02, 45.6, 1.9, 6.02, 4.05, 30.27),
    3: (582.0, 6.48, 44.51, 13.98, 1.4, 1.84, 2.1, 12.36, 51.36),
}


def rows(d5, d8, d13, d27, d32, d35, d39):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (150.309, 11.96, (1.48749, 70.2)),  # 1
        (-481.314, 31.52, None),
        (131.122, 11.14, (1.43387, 95.1)),
        (-245.6, 2.0, (1.72047, 34.7)),
        (467.037, d5, None),  # 5
        (127.182, 3.62, (1.73037, 32.2)),
        (361.846, 1.8, (1.72916, 54.7)),
        (72.346, d8, None),
        (-2309.514, 1.65, (1.72916, 54.7)),
        (330.094, 3.52, None),  # 10
        (-92.981, 1.65, (1.6968, 55.5)),
        (97.379, 3.08, (1.84666, 23.8)),
        (364.057, d13, None),
        (66.257, 7.78, (1.497, 81.5)),
        (-180.827, 0.15, None),  # 15
        (75.55, 4.81, (1.497, 81.5)),
        (874.213, 0.2, None),
        (52.221, 7.56, (1.497, 81.5)),
        (-147.505, 1.5, (1.8515, 40.8)),
        (93.48, 4.64, None),  # 20
        (0.0, 14.72, None),  # 21: stop
        (74.302, 6.23, (1.85478, 24.8)),
        (-36.705, 1.4, (2.001, 29.1)),
        (31.093, 3.56, None),
        (46.201, 1.4, (2.00069, 25.5)),  # 25
        (28.96, 4.92, (1.65412, 39.7)),
        (-365.718, d27, None),
        (36.475, 6.16, (1.56732, 42.8)),
        (-45.198, 0.2, None),
        (-98.335, 1.2, (1.804, 46.5)),  # 30
        (32.069, 3.26, (1.65412, 39.7)),
        (504.25, d32, None),
        (193.985, 1.58, (1.6228, 57)),
        (-200.0, 1.2, (1.497, 81.5)),
        (31.124, d35, None),  # 35
        (-256.193, 2.0, (1.66565, 35.6)),
        (-45.934, 5.2, None),
        (-35.265, 1.3, (1.713, 53.9)),
        (60.693, d39, None),
        (-336.312, 4.54, (1.65412, 39.7)),  # 40
        (-59.94, 42.9, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.8, None),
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
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
print(json.dumps(out))
