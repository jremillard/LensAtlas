"""US20170090163A1/table-1: zoom lens, 23 elements, 51.52 to 135.96 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d7, d15, d20
    1: (51.52, 2.88, 1.39, 14.3, 27.99),
    2: (83.69, 2.89, 19.54, 9.95, 14.19),
    3: (135.96, 2.88, 31.16, 2.69, 9.82),
}


def rows(d7, d15, d20):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (314.4308, 2.29, (1.801, 34.97)),  # 1
        (80.863, 7.4, (1.497, 81.54)),
        (-411.8253, 0.2, None),
        (70.8095, 7.1, (1.43875, 94.94)),
        (0.0, 0.2, None),  # 5
        (69.9388, 5.24, (1.497, 81.54)),
        (243.2625, d7, None),
        (97.335, 6.28, (1.72047, 34.71)),
        (-44.443, 1.54, (1.6223, 53.17)),
        (24.5106, 5.6, None),  # 10
        (-67.3261, 1.41, (1.497, 81.54)),
        (26.821, 4.0, (1.84661, 23.88)),
        (128.9145, 3.13, None),
        (-31.5621, 1.2, (1.91082, 35.25)),
        (268.8915, d15, None),  # 15
        (-454.7411, 2.85, (1.801, 34.97)),
        (-44.3534, 0.1, None),
        (73.4584, 4.26, (1.618, 63.33)),
        (-43.207, 1.17, (1.80518, 25.42)),
        (0.0, d20, None),  # 20
        (0.0, 1.3, None),  # 21: stop
        (27.8674, 7.05, (1.497, 81.54)),
        (-58.7589, 0.15, None),
        (34.5685, 2.57, (1.65412, 39.68)),
        (84.5573, 1.8, None),  # 25
        (-50.7158, 1.1, (1.90366, 31.31)),
        (23.983, 5.21, (1.497, 81.54)),
        (-62.4364, 2.8, None),
        (452.2104, 3.76, (1.80518, 25.42)),
        (-23.371, 0.96, (1.58913, 61.13)),  # 30
        (39.4316, 2.48, None),
        (-40.896, 1.0, (1.801, 34.97)),
        (60.144, 3.97, None),
        (53.07, 5.36, (1.8, 29.84)),
        (-37.6531, 4.95, None),  # 35
        (49.5305, 6.46, (1.48749, 70.24)),
        (-26.093, 1.31, (1.80518, 25.42)),
        (-92.8937, 4.4, None),
        (-27.4751, 1.26, (1.91082, 35.25)),
        (-40.9228, 26.4281, None),  # 40
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 1.1, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
