"""US10732392B2/example-1: zoom lens, 28 elements, 14.48 to 1158.07 mm, f/3.61 to 10.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d9, d19, d28
    1: (14.48, 3.61, 4.06, 160.44, 2.41),
    2: (129.48, 3.66, 74.69, 68.12, 24.1),
    3: (1158.07, 10.83, 93.76, 0.6, 72.56),
}


def rows(d9, d19, d28):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (156.4086, 3.08, (1.48749, 70.24)),  # 1
        (137.5715, 13.53, (1.497, 81.61)),
        (-2690.4796, 0.12, None),
        (164.6514, 4.35, (1.83481, 42.74)),
        (91.0753, 13.89, (1.43875, 94.66)),  # 5
        (430.1425, 10.83, None),
        (106.9569, 17.92, (1.43875, 94.66)),
        (-252.2113, 3.0, (1.48749, 70.24)),
        (341.4095, d9, None),
        (284.2409, 6.75, (1.72916, 54.09)),  # 10
        (60.6573, 12.34, None),
        (191.2295, 2.55, (1.744, 44.79)),
        (108.0008, 6.92, None),
        (542.6107, 1.2, (1.72916, 54.68)),
        (19.5355, 5.75, (1.80518, 25.42)),  # 15
        (40.718, 2.49, None),
        (-51.612, 3.02, (1.80518, 25.42)),
        (-21.5784, 1.2, (1.804, 46.53)),
        (157.5596, d19, None),
        (79.0108, 4.37, (1.497, 81.61)),  # 20
        (-90.0809, 0.25, None),
        (81.7932, 1.98, (1.95375, 32.32)),
        (39.3065, 5.54, (1.43875, 94.66)),
        (-142.7652, 0.12, None),
        (66.0348, 3.41, (1.43875, 94.66)),  # 25
        (1088.9005, 0.28, None),
        (67.5826, 1.85, (1.53996, 59.46)),
        (89.5693, d28, None),
        (0.0, 0.95, None),  # 29: stop
        (145.8665, 1.2, (1.83481, 42.74)),  # 30
        (17.4733, 4.77, (1.57099, 50.8)),
        (-96.7195, 1.74, None),
        (-192.4293, 1.2, (1.72916, 54.09)),
        (73.698, 0.12, None),
        (21.4302, 3.5, (1.69895, 30.13)),  # 35
        (168.6999, 2.3, None),
        (-113.5989, 2.25, (1.804, 46.58)),
        (26.5194, 30.03, None),
        (118.5955, 2.46, (1.68893, 31.07)),
        (-29.4085, 0.12, None),  # 40
        (34.4098, 3.04, (1.497, 81.54)),
        (-26.4219, 0.8, (1.83481, 42.74)),
        (-405.2746, 0.12, None),
        (45.0504, 1.2, (1.7859, 44.2)),
        (24.6473, 4.36, None),  # 45
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, 7.28, None),
        (106.6556, 1.2, (1.8919, 37.13)),
        (13.5664, 3.35, (1.497, 81.54)),
        (-36.385, 5.0, None),  # 50
        (0.0, 1.0, (1.51633, 64.05)),
        (0.0, 19.41, None),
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
    # From surface 50, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[49:-1])
    )
print(json.dumps(out))
