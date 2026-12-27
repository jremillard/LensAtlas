"""US10295807B2/example-9: zoom lens, 14 elements, 12.748 to 734.949 mm, f/3.9 to 7.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d7, d13, d16
    1: (12.748, 3.9, 7.431, 206.335, 1.511),
    2: (80.507, 4.9, 92.639, 98.372, 24.266),
    3: (734.949, 7.81, 124.983, 5.46, 84.834),
}


def rows(d7, d13, d16):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.92676, 2.52, (1.5168, 64.2)),  # 1
        (94.52577, 19.006, (1.497, 81.54)),
        (-284.04969, 1.173, None),
        (110.32871, 13.036, (1.497, 81.54)),
        (0.0, 1.726, None),  # 5
        (-783.87662, 4.124, (1.72342, 37.95)),
        (212.69797, d7, None),
        (144.41987, 2.025, (2.00069, 25.46)),
        (30.00032, 4.702, (1.92286, 20.88)),
        (54.64235, 4.667, None),  # 10
        (-55.60288, 1.02, (1.834, 37.16)),
        (23.68466, 4.883, (1.95906, 17.47)),
        (66.90974, d13, None),
        (94.08195, 3.95, (1.713, 53.87)),
        (-25.23538, 1.0, (1.90366, 31.31)),  # 15
        (-53.80885, d16, None),
        (0.0, 3.1, None),  # 17: stop
        (-63.14015, 1.0, (1.7725, 49.6)),
        (-527.19303, 0.1, None),
        (22.09258, 4.835, (1.618, 63.33)),  # 20
        (34.67478, 12.727, None),
        (47.56759, 4.984, (1.883, 40.76)),
        (12.20283, 3.178, (1.59551, 39.24)),
        (-230.44814, 20.0, None),
        (0.0, 1.5, (1.5168, 64.2)),  # 25
        (0.0, 22.848, None),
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
