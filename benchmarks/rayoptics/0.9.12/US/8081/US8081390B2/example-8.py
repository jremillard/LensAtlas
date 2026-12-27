"""US8081390B2/example-8: zoom lens, 17 elements, 82.4 to 388 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26, d29; F/4 is assumed, no result depends on it
    1: (82.4, 4.0, 2.0, 22.31, 4.73, 45.97, 34.19, 41.01305),
    2: (200.0, 4.0, 43.43, 12.32, 14.71, 35.82, 20.88, 64.453746),
    3: (388.0, 4.0, 62.0, 1.4, 25.64, 37.09, 3.5, 80.567605),
}


def rows(d5, d13, d19, d21, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (139.2879, 3.6, (1.80518, 25.4)),  # 1
        (90.2175, 12.0, (1.49782, 82.6)),
        (-296.6901, 0.2, None),
        (81.6176, 6.0, (1.49782, 82.6)),
        (165.5421, d5, None),  # 5
        (230.8502, 3.8, (1.80518, 25.4)),
        (-82.0365, 1.8, (1.8061, 40.9)),
        (37.0535, 4.0, None),
        (47.2032, 1.7, (1.64, 60.1)),
        (26.2689, 6.5, (1.80384, 33.9)),  # 10
        (63.7326, 5.2, None),
        (-51.1445, 2.0, (1.795, 45.3)),
        (6222.1046, d13, None),
        (76.1841, 5.5, (1.64, 60.1)),
        (-71.2186, 0.2, None),  # 15
        (45.027, 5.2, (1.49782, 82.6)),
        (448.2923, 2.0, (1.7725, 49.6)),
        (54.0505, 2.5, None),
        (0.0, d19, None),  # 19: stop
        (-31.6329, 2.5, (1.62041, 60.3)),  # 20
        (-43.3968, d21, None),
        (191.6004, 5.1, (1.48749, 70.5)),
        (-29.8123, 1.5, (1.80518, 25.4)),
        (-49.5451, 0.2, None),
        (65.3831, 2.9, (1.48749, 70.5)),  # 25
        (-481.266, d26, None),
        (-309.2184, 1.4, (1.795, 45.3)),
        (25.5516, 4.0, (1.80518, 25.4)),
        (66.9205, d29, None),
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
