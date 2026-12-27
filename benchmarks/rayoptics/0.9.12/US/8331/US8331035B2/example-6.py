"""US8331035B2/example-6: zoom lens, 13 elements, 40.79 to 146.73 mm, f/4.08 to 5.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d21, d25
    1: (40.79, 4.08, 3.01, 17.62, 9.07, 17.35),
    2: (77.52, 4.39, 33.2, 5.12, 12.21, 20.99),
    3: (146.73, 5.71, 59.24, 1.0, 0.9, 45.69),
}


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (82.056, 5.1, (1.48749, 70.23)),  # 1
        (-87.248, 2.1, (1.80518, 25.42)),
        (-165.805, d3, None),
        (74.072, 1.85, (1.72916, 54.68)),
        (16.441, 1.23, None),  # 5
        (17.163, 2.89, (1.84666, 23.78)),
        (28.867, 2.14, None),
        (-32.491, 1.0, (1.713, 53.87)),
        (-346.978, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (35.659, 2.63, (1.51633, 64.14)),
        (-73.225, 0.14, None),
        (19.262, 3.98, (1.48749, 70.23)),
        (-49.611, 1.0, (1.90366, 31.32)),
        (349.277, 7.39, None),  # 15
        (-117.449, 1.8, (1.834, 37.16)),
        (20.564, 2.08, None),
        (108.019, 2.45, (1.51633, 64.14)),
        (-30.167, 0.15, None),
        (23.731, 2.7, (1.60311, 60.64)),  # 20
        (-212.968, d21, None),
        (-39.959, 1.11, (1.63387, 23.38)),
        (-23.383, 4.19, None),
        (-20.354, 1.0, (1.57099, 50.8)),
        (164.625, d25, None),  # 25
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
