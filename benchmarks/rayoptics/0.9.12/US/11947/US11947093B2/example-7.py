"""US11947093B2/example-7: zoom lens, 23 elements, 8.284 to 277.476 mm, f/1.85 to 4.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d41
    1: (8.284, 1.85, 0.92, 63.426, 7.336, 2.847, 36.469, 4.456),
    2: (159.476, 2.4, 58.814, 2.788, 1.145, 11.782, 36.469, 4.456),
    3: (14.414, 3.23, 0.92, 63.426, 7.336, 27.976, 2.372, 13.421),
    4: (277.476, 4.18, 58.814, 2.788, 1.145, 36.911, 2.372, 13.421),
}


def rows(d8, d17, d20, d26, d29, d41):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (304.97015, 2.4, (1.89467, 28.48)),  # 1
        (87.71505, 1.5, None),
        (91.223, 10.75, (1.437, 95.1)),
        (-436.31304, 0.12, None),
        (94.37338, 8.5, (1.55035, 75.49)),  # 5
        (-2055.47786, 0.12, None),
        (72.82012, 6.25, (1.76385, 48.49)),
        (209.93607, d8, None),
        (171.73298, 0.82, (2.00083, 27.14)),
        (17.80256, 5.35, None),  # 10
        (386.7045, 0.7, (1.89131, 38.87)),
        (126.64977, 1.625, None),
        (-168.11072, 5.285, (1.89961, 20.07)),
        (-19.32686, 0.74, (1.89998, 38)),
        (74.77239, 0.375, None),  # 15
        (33.38726, 2.413, (1.82157, 23.93)),
        (109.2046, d17, None),
        (-33.42421, 0.75, (1.89466, 33.24)),
        (43.57909, 2.05, (1.98611, 16.48)),
        (-550.11542, d20, None),  # 20
        (0.0, 2.0, None),  # 21: stop
        (-170.72763, 2.5, (1.83745, 36.36)),
        (-44.12348, 0.12, None),
        (48.57032, 5.278, (1.59505, 61.34)),
        (-37.1253, 0.92, (1.91601, 19.35)),  # 25
        (-94.28149, d26, None),
        (-1106.70059, 3.76, (1.64066, 34.24)),
        (-34.98283, 2.0, (1.76173, 51.83)),
        (70.44351, d29, None),
        (39.85403, 7.0, (1.51601, 52)),  # 30
        (-84.57343, 0.12, None),
        (35.63828, 5.824, (1.57052, 62.29)),
        (1312.09071, 0.13, None),
        (137.80344, 4.547, (1.67091, 57.95)),
        (-45.7617, 1.662, (1.78821, 48.45)),  # 35
        (24.64894, 2.478, None),
        (37.89526, 7.941, (1.55083, 74.29)),
        (-23.55653, 1.2, (1.8691, 33.82)),
        (-451.16994, 0.12, None),
        (51.38111, 2.762, (1.6021, 61.07)),  # 40
        (-420.50497, d41, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.511, None),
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
