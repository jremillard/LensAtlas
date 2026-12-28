"""US8305692B2/embodiment-2: zoom lens, 15 elements, 61.5 to 55.218 mm, f/2.06 to 4.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent

POSITIONS = {  # focal length, F-number, object distance, d9, d17, d18, d25, d28
    1: (61.5, 2.06, 1e10, 1.0, 19.8528, 7.65, 1.0037, 41.763066),
    2: (55.2183, 4.1, 110.861, 19.4981, 1.3546, 1.5, 7.1537, 41.763341),
}


def rows(d9, d17, d18, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (440.6688, 3.6941, (1.713, 53.8)),  # 1
        (-139.1139, 0.2, None),
        (80.4222, 3.4057, (1.6968, 55.5)),
        (559.9578, 0.2, None),
        (41.0752, 4.6664, (1.6968, 55.5)),  # 5
        (259.6353, 0.4609, None),
        (1284.054, 1.2, (1.78472, 25.7)),
        (30.2238, 4.386, (1.7725, 49.6)),
        (175.0786, d9, None),
        (104.2604, 1.2, (1.7725, 49.6)),  # 10
        (24.7276, 3.7488, None),
        (-57.9805, 1.0, (1.61272, 58.8)),
        (22.0041, 0.9339, None),
        (26.3458, 4.1293, (1.84666, 23.8)),
        (-133.2816, 0.9854, None),  # 15
        (-42.6266, 1.0, (1.8061, 33.3)),
        (508.8701, d17, None),
        (0.0, d18, None),  # 18: stop
        (2776.4246, 3.5072, (1.79952, 42.2)),
        (-48.9393, 0.2, None),  # 20
        (80.8759, 1.2, (1.78472, 25.7)),
        (27.6346, 5.587, (1.497, 81.6)),
        (-111.9208, 0.2, None),
        (60.7002, 5.1241, (1.497, 81.6)),
        (-43.4654, d25, None),  # 25
        (-48.5519, 1.0, (1.6727, 32.1)),
        (23.3187, 4.6792, (1.84666, 23.8)),
        (89.1954, d28, None),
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
