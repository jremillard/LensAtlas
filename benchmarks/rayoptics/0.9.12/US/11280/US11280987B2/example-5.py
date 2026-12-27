"""US11280987B2/example-5: zoom lens, 29 elements, 9.832 to 436.085 mm, f/2.08 to 4.21. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d10, d12, d20, d23, d28
    1: (9.832, 2.08, 1.245, 1.5, 47.341, 78.616, 6.981),
    2: (218.839, 2.12, 2.417, 111.292, 1.467, 2.284, 18.222),
    3: (436.085, 4.21, 1.058, 118.91, 9.527, 4.957, 1.231),
}


def rows(d10, d12, d20, d23, d28):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1051.8131, 3.0, (1.82964, 44.89)),  # 1
        (152.5556, 2.427, None),
        (159.89751, 13.859, (1.43387, 95.18)),
        (-734.77564, 13.446, None),
        (230.20665, 7.928, (1.43387, 95.18)),  # 5
        (-5057.72441, 0.12, None),
        (171.81084, 9.839, (1.43387, 95.18)),
        (2775099.34242, 0.282, None),
        (116.31797, 14.19, (1.43387, 95.18)),
        (-1191.06939, d10, None),  # 10
        (-3131.72775, 2.55, (1.55052, 72.23)),
        (559.77131, d12, None),
        (579.06784, 1.2, (1.96578, 30.29)),
        (22.76441, 6.613, None),
        (-54.41931, 5.093, (1.89286, 20.36)),  # 15
        (-22.11761, 1.21, (1.8919, 37.13)),
        (301.31867, 0.12, None),
        (51.9135, 1.2, (2.00001, 17.34)),
        (39.46575, 4.089, (1.87582, 22.8)),
        (-345.51314, d20, None),  # 20
        (-81.16312, 1.21, (1.53188, 75.1)),
        (78.39258, 1.2, (1.9, 34.39)),
        (169.28533, d23, None),
        (-296.19284, 4.028, (1.80241, 26.13)),
        (-41.88603, 0.96, (1.81529, 43.63)),  # 25
        (-312.28017, 2.093, None),
        (-62.71952, 0.96, (1.883, 40.76)),
        (-224.00273, d28, None),
        (0.0, 1.149, None),  # 29: stop
        (575.0001, 4.286, (1.74637, 53.36)),  # 30
        (-58.72936, 0.12, None),
        (110.83395, 4.853, (1.46727, 89.84)),
        (-96.76277, 0.12, None),
        (62.69869, 8.187, (1.49697, 84.82)),
        (-52.08496, 1.28, (1.79192, 30.08)),  # 35
        (-94.5762, 0.182, None),
        (-126.94212, 1.2, (1.88687, 21.03)),
        (976.67406, 5.363, None),
        (-92.02203, 1.0, (1.80522, 46.58)),
        (65.88382, 0.12, None),  # 40
        (48.6164, 3.223, (1.83586, 23.54)),
        (112.5235, 47.833, None),
        (80.57501, 12.282, (1.718, 36.72)),
        (-121.24667, 1.875, None),
        (66.89115, 1.081, (1.89987, 37.92)),  # 45
        (22.35256, 9.219, (1.63484, 63.55)),
        (-124.36852, 3.145, None),
        (-52.01559, 4.876, (1.48749, 70.24)),
        (-22.66865, 0.92, (1.81801, 45.92)),
        (222.74262, 0.12, None),  # 50
        (96.97878, 7.386, (1.48749, 70.24)),
        (-29.59806, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 2.258, None),  # 55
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
