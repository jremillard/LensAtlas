"""US12704702B2/embodiment-3: zoom lens, 22 elements, 185 to 582 mm, f/5.15 to 6.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d2, d5, d10, d29, d32, d36
    1: (185.0, 5.15, 23.56, 3.7, 93.66, 8.19, 7.24, 16.11),
    2: (300.0, 5.7, 30.24, 23.66, 54.53, 9.09, 4.2, 30.75),
    3: (582.0, 6.48, 34.26, 44.96, 1.4, 2.1, 11.25, 58.5),
}


def rows(d2, d5, d10, d29, d32, d36):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (171.183, 11.8, (1.48749, 70.2)),  # 1
        (-365.868, d2, None),
        (156.403, 10.88, (1.43875, 94.7)),
        (-174.417, 2.0, (1.72047, 34.7)),
        (1520.907, d5, None),  # 5
        (1457.41, 1.65, (1.72916, 54.7)),
        (90.618, 6.26, None),
        (-116.957, 1.65, (1.61997, 63.9)),
        (101.643, 3.39, (1.963, 24.1)),
        (341.95, d10, None),  # 10
        (80.016, 7.53, (1.437, 95.1)),
        (-251.597, 0.15, None),
        (75.326, 5.81, (1.497, 81.5)),
        (1255.391, 0.2, None),
        (56.201, 7.88, (1.497, 81.5)),  # 15
        (-237.07, 1.5, (1.804, 46.5)),
        (107.504, 11.75, None),
        (0.0, 13.02, None),  # 18: stop
        (121.14, 4.48, (1.84666, 23.8)),
        (-53.408, 1.4, (2.001, 29.1)),  # 20
        (34.485, 4.2, None),
        (49.075, 1.4, (2.0509, 26.9)),
        (31.559, 6.0, (1.65412, 39.7)),
        (-384.167, 3.57, None),
        (41.062, 5.54, (1.60342, 38)),  # 25
        (-56.35, 0.2, None),
        (-111.876, 1.2, (1.90366, 31.3)),
        (33.303, 4.68, (1.77047, 29.7)),
        (-705.298, d29, None),
        (115.786, 1.9, (1.6134, 44.3)),  # 30
        (-722.133, 1.1, (1.59282, 68.6)),
        (31.234, d32, None),
        (-166.953, 1.81, (1.73037, 32.2)),
        (-49.201, 6.18, None),
        (-38.662, 1.3, (1.7725, 49.6)),  # 35
        (85.508, d36, None),
        (2295.727, 4.64, (1.66565, 35.6)),
        (-76.977, 40.37, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.8, None),  # 40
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
print(json.dumps(out))
