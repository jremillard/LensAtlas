"""US11947093B2/example-2: zoom lens, 24 elements, 8.28 to 309.047 mm, f/1.85 to 4.7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d31, d43
    1: (8.28, 1.85, 0.833, 63.681, 7.626, 4.003, 2.488, 37.095, 4.81),
    2: (159.382, 2.42, 59.848, 2.9, 0.866, 12.529, 2.488, 37.095, 4.81),
    3: (16.054, 3.6, 0.833, 63.681, 7.626, 28.828, 1.238, 1.075, 17.252),
    4: (309.047, 4.7, 59.848, 2.9, 0.866, 37.354, 1.238, 1.075, 17.252),
}


def rows(d8, d17, d20, d26, d29, d31, d43):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (628.59217, 2.4, (1.89401, 27.26)),  # 1
        (101.9897, 1.5, None),
        (112.51613, 10.75, (1.437, 95.1)),
        (-289.61119, 0.12, None),
        (102.29619, 8.5, (1.58439, 69.99)),  # 5
        (-937.6294, 0.12, None),
        (71.79249, 6.284, (1.76385, 48.49)),
        (201.84861, d8, None),
        (147.867, 0.82, (2.00092, 28.08)),
        (17.96664, 5.35, None),  # 10
        (368.73581, 0.7, (1.86684, 41.32)),
        (129.68485, 1.625, None),
        (-191.64301, 5.285, (1.88351, 20.82)),
        (-20.04606, 0.74, (1.89877, 38.12)),
        (72.38176, 0.375, None),  # 15
        (33.73438, 2.445, (1.84619, 22.69)),
        (113.41742, d17, None),
        (-33.11322, 0.75, (1.89134, 33.52)),
        (40.1799, 2.387, (1.98595, 16.49)),
        (-1334.19518, d20, None),  # 20
        (0.0, 2.0, None),  # 21: stop
        (-180.69368, 2.5, (1.77776, 50.22)),
        (-41.36621, 0.12, None),
        (46.68943, 5.42, (1.61747, 60.48)),
        (-37.73235, 0.92, (1.95059, 21.23)),  # 25
        (-102.8364, d26, None),
        (585.81889, 2.981, (1.79265, 25.37)),
        (-37.57149, 1.0, (1.89983, 38.02)),
        (-843.56485, d29, None),
        (-227.45443, 1.0, (1.82779, 45.22)),  # 30
        (64.96556, d31, None),
        (42.24025, 7.1, (1.52478, 50.35)),
        (-84.901, 0.221, None),
        (37.40599, 5.727, (1.56779, 42.29)),
        (-1120.68262, 0.477, None),  # 35
        (210.99737, 4.643, (1.61315, 60.65)),
        (-46.85198, 1.52, (1.69984, 37.14)),
        (24.80836, 1.534, None),
        (35.38176, 8.41, (1.53355, 76.62)),
        (-24.5834, 1.2, (1.8962, 37.08)),  # 40
        (-281.70662, 0.12, None),
        (52.59357, 2.806, (1.516, 64.38)),
        (-377.05382, d43, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),  # 45
        (0.0, 5.51, None),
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
