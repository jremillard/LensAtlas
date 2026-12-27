"""US8331035B2/example-3: zoom lens, 13 elements, 40.88 to 146.91 mm, f/4.08 to 5.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d22, d26
    1: (40.88, 4.08, 1.17, 17.62, 9.49, 16.81),
    2: (77.42, 4.39, 35.49, 5.12, 10.87, 19.99),
    3: (146.91, 5.71, 56.69, 1.0, 1.23, 44.75),
}


def rows(d4, d10, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.021, 5.1, (1.48749, 70.23)),  # 1
        (-95.003, 1.02, None),
        (-92.454, 2.1, (1.80518, 25.42)),
        (-182.076, d4, None),
        (2229.024, 1.0, (1.72916, 54.68)),  # 5
        (19.773, 1.26, None),
        (20.95, 2.01, (1.84666, 23.78)),
        (38.779, 1.95, None),
        (-32.76, 1.0, (1.713, 53.87)),
        (-88.704, d10, None),  # 10
        (0.0, 1.7, None),  # 11: stop
        (56.044, 2.28, (1.51633, 64.14)),
        (-64.509, 0.14, None),
        (21.499, 4.22, (1.48749, 70.23)),
        (-40.786, 1.0, (1.90366, 31.32)),  # 15
        (-148.154, 9.23, None),
        (-43.203, 1.8, (1.834, 37.16)),
        (26.121, 2.72, None),
        (93.813, 2.7, (1.51633, 64.14)),
        (-26.277, 0.14, None),  # 20
        (29.694, 2.65, (1.60311, 60.64)),
        (-78.103, d22, None),
        (-35.969, 0.9, (1.634, 22.88)),
        (-22.585, 4.38, None),
        (-19.718, 1.0, (1.57099, 50.8)),  # 25
        (87.496, d26, None),
        (0.0, 4.7, (1.51633, 64.14)),
        (0.0, 1.6, None),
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
