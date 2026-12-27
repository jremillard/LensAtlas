"""US11567307B2/example-1: zoom lens, 31 elements, 20.5 to 780.1 mm, f/4.2 to 8.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d8, d16, d23
    1: (20.5, 4.2, 2.7897, 178.4195, 5.347),
    2: (126.5, 5.03, 70.6841, 82.3754, 33.4967),
    3: (780.1, 8.3, 93.6903, 3.0468, 89.8191),
}


def rows(d8, d16, d23):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (166.0458, 4.0, (1.51633, 64.14)),  # 1
        (112.9379, 21.0, (1.497, 81.54)),
        (-312.958, 1.0, None),
        (142.3417, 15.0, (1.497, 81.54)),
        (-242.3717, 4.0, (1.79952, 42.22)),  # 5
        (195.9686, 5.0, None),
        (119.794, 12.0, (1.497, 81.54)),
        (411.8138, d8, None),
        (82.4139, 5.0, (1.963, 24.11)),
        (-59.2378, 2.01, (1.8061, 40.93)),  # 10
        (24.0543, 5.0, None),
        (-28.6661, 4.0, (1.713, 53.87)),
        (-86.4771, 2.0, None),
        (-32.6016, 7.0, (1.6727, 32.1)),
        (-20.7725, 1.51, (1.60311, 60.64)),  # 15
        (-57.4517, d16, None),
        (251.1119, 4.0, (1.497, 81.54)),
        (-96.351, 0.2, None),
        (43.0848, 4.0, (1.497, 81.54)),
        (3803.569, 0.5, None),  # 20
        (117.0905, 1.1211, (1.804, 46.58)),
        (26.9661, 5.8211, (1.53775, 74.7)),
        (1164.6058, d23, None),
        (0.0, 3.0532, None),  # 24: stop
        (118.9011, 5.0, (1.744, 44.79)),  # 25
        (-59.1209, 1.0, None),
        (-29.7531, 1.0, (1.834, 37.21)),
        (147.8947, 4.01, (1.51742, 52.43)),
        (-24.5, 0.2, None),
        (-103.8858, 1.0, (1.6968, 55.53)),  # 30
        (67.6286, 3.6522, None),
        (-166.1516, 1.0, (1.6968, 55.53)),
        (78.1349, 0.2, None),
        (20.0226, 4.695, (1.8, 29.84)),
        (42.1333, 1.0, None),  # 35
        (89.2272, 1.7764, (1.603, 65.44)),
        (21.5538, 1.5, None),
        (67.3255, 3.0465, (1.65412, 39.68)),
        (-60.5367, 0.1, None),
        (21.0488, 4.0, (1.54814, 45.78)),  # 40
        (-26.3658, 1.0, (1.85478, 24.8)),
        (140.1678, 2.0, None),
        (-41.8839, 1.0, (1.788, 47.37)),
        (23.4749, 3.7239, (1.8061, 40.93)),
        (43.5903, 2.0, None),  # 45
        (-56.0501, 2.543, (1.72916, 54.09)),
        (37.8153, 5.01, (1.60562, 43.71)),
        (-22.8814, 28.6055, None),
        (56.7814, 5.099, (1.8, 29.84)),
        (124.8251, 0.7, None),  # 50
        (54.1871, 5.5415, (1.51742, 52.43)),
        (-22.1912, 2.0, (1.85478, 24.8)),
        (-178.1521, 6.0, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 7.6537, None),  # 55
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
