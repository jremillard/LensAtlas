"""US5264965A/embodiment-4: zoom lens, 13 elements, 29.02 to 101.6 mm, f/4.1 to 5.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, s8, d13, d18, d24
    1: (29.02, 4.1, 42.9, 41.4, 2.42, 15.09, 40.22),
    2: (57, 4.9, 14.11, 12.61, 9.18, 8.33, 53.04),
    3: (101.6, 5.8, 2.9, 1.4, 15.11, 2.4, 76.73),
}


def rows(d8, s8, d13, d18, d24):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (190, 3.35, (1.6968, 55.5)),  # 1
        (-2060, 0.1, None),
        (107.46, 1.4, (1.7725, 49.6)),
        (25.2, 8.75, None),
        (-90.036, 1.2, (1.7725, 49.6)),  # 5
        (44.7, 0.1, None),
        (39.01, 4.85, (1.84666, 23.8)),
        (646.382, s8, None),
        (0.0, d8 - s8, None),  # 9: stop
        (55.762, 4.3, (1.618, 63.4)),  # 10
        (-55.762, 0.1, None),
        (31.342, 6.3, (1.713, 53.8)),
        (-31.342, 1.1, (1.80518, 25.4)),
        (85.68, d13, None),
        (-520, 3.9, (1.80518, 25.4)),  # 15
        (-14.9, 1.1, (1.834, 37.2)),
        (58.75, 1.0, None),
        (-120, 1.1, (1.83481, 42.7)),
        (83.914, d18, None),
        (110, 6.73, (1.48749, 70.2)),  # 20
        (-24.582, 0.1, None),
        (60.35, 5.3, (1.48749, 70.2)),
        (-53.304, 2.23, None),
        (-26.25, 1.2, (1.804, 46.6)),
        (-94.754, d24, None),  # 25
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
