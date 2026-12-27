"""US11480776B2/example-2: zoom lens, 14 elements, 8.1 to 15.07 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d8, d10, d20, d27
    1: (8.1, 4.1, 3.88, 17.92, 7.77, 13.13),
    2: (11.97, 4.1, 3.84, 6.25, 4.16, 24.44),
    3: (15.07, 4.1, 3.41, 1.7, 3.54, 31.63),
}


def rows(d8, d10, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.371, 2.5, (1.76385, 48.5)),  # 1
        (14.745, 14.38, None),
        (263.184, 1.35, (1.53775, 74.7)),
        (20.476, 5.83, None),
        (-39.045, 1.2, (1.59282, 68.6)),  # 5
        (33.526, 0.24, None),
        (26.797, 6.12, (1.85025, 30.1)),
        (-37.028, d8, None),
        (-25.901, 1.3, (1.91082, 35.3)),
        (-122.028, d10, None),  # 10
        (0.0, 1.0, None),
        (24.286, 2.5, (1.48749, 70.2)),
        (-95.78, 0.2, None),
        (20.038, 1.0, (1.95375, 32.3)),
        (11.039, 3.62, (1.51742, 52.4)),  # 15
        (231.303, 2.5, None),
        (0.0, 6.09, None),  # 17: stop
        (1764.677, 0.9, (1.673, 38.3)),
        (15.325, 3.96, (1.76385, 48.5)),
        (-112.119, d20, None),  # 20
        (53.37, 3.77, (1.437, 95.1)),
        (-76.916, 0.3, None),
        (-276.683, 6.34, (1.437, 95.1)),
        (-16.095, 1.2, (1.883, 40.8)),
        (-21.73, 0.94, None),  # 25
        (-17.489, 1.4, (1.883, 40.8)),
        (-24.438, d27, None),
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
