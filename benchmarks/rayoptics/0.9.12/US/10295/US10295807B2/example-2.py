"""US10295807B2/example-2: zoom lens, 13 elements, 12.753 to 735.192 mm, f/3.9 to 7.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d12, d17
    1: (12.753, 3.9, 8.217, 200.368, 2.57),
    2: (80.533, 3.89, 99.222, 90.382, 21.552),
    3: (735.192, 7.44, 134.665, 3.471, 73.02),
}


def rows(d7, d12, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (191.96674, 2.52, (1.5168, 64.2)),  # 1
        (89.5781, 19.306, (1.497, 81.54)),
        (-334.49552, 0.1, None),
        (124.91815, 11.777, (1.497, 81.54)),
        (0.0, 1.186, None),  # 5
        (-1114.04803, 4.0, (1.7495, 35.28)),
        (307.73374, d7, None),
        (-127.90411, 1.0, (2.00069, 25.46)),
        (64.96425, 4.9, None),
        (-46.51945, 6.385, (1.94595, 17.98)),  # 10
        (-21.29165, 1.02, (1.7859, 44.2)),
        (440.99164, d12, None),
        (89.62122, 3.704, (1.618, 63.33)),
        (-105.03844, 0.1, None),
        (54.90015, 1.0, (1.90366, 31.31)),  # 15
        (28.2374, 5.02, (1.618, 63.33)),
        (928.71657, d17, None),
        (0.0, 4.719, None),  # 18: stop
        (-51.6299, 1.095, (1.51823, 58.9)),
        (-103.58156, 35.333, None),  # 20
        (-195.58114, 2.501, (1.51823, 58.9)),
        (-33.67121, 0.993, None),
        (14.14366, 2.048, (1.8044, 39.59)),
        (10.9919, 20.0, None),
        (0.0, 1.5, (1.5168, 64.2)),  # 25
        (0.0, 11.011, None),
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
