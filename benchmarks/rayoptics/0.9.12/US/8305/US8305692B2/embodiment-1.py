"""US8305692B2/embodiment-1: zoom lens, 14 elements, 61.5 to 52.358 mm, f/2.06 to 4.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d9, d14, d15, d22, d25
    1: (61.5, 2.06, 1e10, 1.5848, 17.2873, 13.2179, 1.8205, 41.772359),
    2: (65.1885, 2.46, 333.194, 4.6948, 14.1774, 10.5905, 4.4479, 41.77235),
    3: (52.3578, 4.1, 106.839, 17.4252, 1.447, 1.5, 13.5384, 41.772779),
}


def rows(d9, d14, d15, d22, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (607.1412, 2.8588, (1.8061, 33.3)),  # 1
        (-150.8774, 0.2, None),
        (106.5613, 3.2664, (1.8061, 40.9)),
        (-386.7796, 0.2, None),
        (52.1704, 5.9043, (1.497, 81.6)),  # 5
        (-63.6877, 1.2, (1.7552, 27.5)),
        (63.6877, 0.2, None),
        (33.344, 4.0301, (1.497, 81.6)),
        (-900.5149, d9, None),
        (-141.8233, 1.2, (1.804, 46.6)),  # 10
        (24.1327, 3.7206, None),
        (-53.8762, 1.0, (1.5168, 64.2)),
        (29.0865, 3.3409, (1.84666, 23.8)),
        (243.7428, d14, None),
        (0.0, d15, None),  # 15: stop
        (229.923, 3.862, (1.6968, 55.5)),
        (-50.2559, 0.2, None),
        (62.0642, 5.3744, (1.7725, 49.6)),
        (-44.0094, 1.2, (1.72825, 28.5)),
        (35.9734, 1.69, None),  # 20
        (45.2188, 4.7774, (1.6968, 55.5)),
        (-88.548, d22, None),
        (-58.5066, 1.0, (1.54072, 47.2)),
        (43.5528, 2.321, (1.84666, 23.8)),
        (88.0, d25, None),  # 25
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
