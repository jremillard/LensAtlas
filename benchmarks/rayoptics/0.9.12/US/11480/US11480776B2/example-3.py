"""US11480776B2/example-3: zoom lens, 11 elements, 8.1 to 14.9 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d8, d16, d22
    1: (8.1, 4.1, 25.51, 4.8, 13.32),
    2: (11.12, 4.1, 12.33, 4.85, 17.61),
    3: (14.9, 4.1, 3.31, 4.77, 23.08),
}


def rows(d8, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.873, 2.5, (1.76385, 48.5)),  # 1
        (14.974, 13.68, None),
        (-230.641, 1.35, (1.53775, 74.7)),
        (22.011, 4.85, None),
        (-68.215, 1.2, (1.883, 40.8)),  # 5
        (67.659, 0.24, None),
        (32.48, 4.86, (1.7888, 28.4)),
        (-72.841, d8, None),
        (0.0, 1.0, None),
        (18.484, 1.0, (1.95375, 32.3)),  # 10
        (10.327, 4.7, (1.61772, 49.8)),
        (-156.686, 2.5, None),
        (0.0, 6.15, None),  # 13: stop
        (194.627, 0.9, (1.673, 38.1)),
        (11.192, 4.23, (1.76385, 48.5)),  # 15
        (-209.302, d16, None),
        (49.01, 4.2, (1.43875, 94.7)),
        (-31.263, 0.8, None),
        (306.566, 3.91, (1.43875, 94.7)),
        (-26.719, 2.06, None),  # 20
        (-14.575, 1.4, (2.001, 29.1)),
        (-30.176, d22, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
