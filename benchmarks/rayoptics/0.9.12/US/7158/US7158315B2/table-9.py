"""US7158315B2/table-9: zoom lens, 17 elements, 69.99 to 299.93 mm, f/4.31 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d19, d27, d33
    1: (69.99, 4.31, 7.77097, 25.75941, 3.9428, 10.15139, 50.269537),
    2: (134.96, 5.28, 31.32565, 15.14446, 7.03157, 2.54225, 74.119067),
    3: (299.93, 5.77, 57.66235, 0.5, 7.76808, 0.5, 85.256962),
}


def rows(d5, d10, d19, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.7828, 1.5, (1.80518, 25.43)),  # 1
        (74.2801, 7.7806, (1.497, 81.61)),
        (-314.2885, 0.5, None),
        (84.1721, 4.0034, (1.497, 81.61)),
        (192.0413, d5, None),  # 5
        (-289.0462, 1.5, (1.7725, 49.61)),
        (37.2942, 5.1639, None),
        (-36.2718, 1.5, (1.713, 53.85)),
        (42.307, 3.9288, (1.84666, 23.78)),
        (-275.68, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (0.0, 2.5521, (1.7725, 49.61)),
        (-91.7378, 0.5, None),
        (44.2611, 6.7347, (1.497, 81.61)),
        (-34.2879, 0.6605, None),  # 15
        (-32.1236, 1.5, (1.834, 37.17)),
        (-239.8905, 0.5, None),
        (48.9662, 4.7058, (1.497, 81.61)),
        (-95.8226, d19, None),
        (38.722, 5.1115, (1.497, 81.61)),  # 20
        (-81.1156, 3.8, None),
        (-1244.0407, 1.5, (1.816, 46.63)),
        (18.1395, 0.5544, None),
        (18.4154, 3.9902, (1.6398, 34.47)),
        (57.0111, 3.8499, None),  # 25
        (-24.5068, 1.5, (1.7432, 49.32)),
        (-42.234, d27, None),
        (106.2163, 1.5, (1.84666, 23.78)),
        (36.1752, 3.2036, None),
        (51.9898, 4.5496, (1.6668, 33.04)),  # 30
        (-45.3816, 3.9985, None),
        (-24.1064, 1.5, (1.816, 46.63)),
        (-36.1573, d33, None),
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
