"""US10295807B2/example-6: zoom lens, 14 elements, 12.746 to 734.831 mm, f/3.9 to 7.45. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d7, d13, d18
    1: (12.746, 3.9, 8.232, 197.009, 4.02),
    2: (80.494, 3.89, 95.653, 89.986, 23.622),
    3: (734.831, 7.45, 129.445, 3.371, 76.446),
}


def rows(d7, d13, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (162.83295, 2.52, (1.5168, 64.2)),  # 1
        (97.03196, 18.237, (1.497, 81.54)),
        (-320.11075, 0.1, None),
        (120.70708, 11.938, (1.497, 81.54)),
        (0.0, 1.669, None),  # 5
        (-715.57927, 4.0, (1.72342, 37.95)),
        (249.37292, d7, None),
        (3498.29151, 1.0, (2.00069, 25.46)),
        (21.68831, 4.483, (1.92286, 20.88)),
        (48.22412, 4.262, None),  # 10
        (-46.03674, 6.728, (1.95906, 17.47)),
        (-19.65817, 1.02, (1.90366, 31.31)),
        (-454.92022, d13, None),
        (89.74452, 3.425, (1.618, 63.33)),
        (-106.98162, 0.1, None),  # 15
        (54.76088, 1.0, (1.90366, 31.31)),
        (28.5614, 4.535, (1.618, 63.33)),
        (684.86066, d18, None),
        (0.0, 5.444, None),  # 19: stop
        (-48.94954, 1.096, (1.5168, 64.2)),  # 20
        (-112.20951, 32.772, None),
        (90.78467, 2.327, (1.5168, 64.2)),
        (-46.73242, 1.337, None),
        (16.21666, 1.856, (1.83481, 42.72)),
        (12.24512, 20.0, None),  # 25
        (0.0, 1.5, (1.5168, 64.2)),
        (0.0, 11.75, None),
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
