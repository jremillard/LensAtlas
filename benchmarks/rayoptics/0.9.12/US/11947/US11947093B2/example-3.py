"""US11947093B2/example-3: zoom lens, 24 elements, 8.276 to 308.98 mm, f/1.85 to 4.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d31, d43
    1: (8.276, 1.85, 0.989, 63.137, 7.8, 3.651, 2.541, 37.792, 4.749),
    2: (159.311, 2.42, 59.176, 3.001, 1.13, 12.27, 2.541, 37.792, 4.749),
    3: (16.051, 3.6, 0.989, 63.137, 7.8, 29.098, 1.291, 1.235, 17.112),
    4: (308.98, 4.71, 59.176, 3.001, 1.13, 37.717, 1.291, 1.235, 17.112),
}


def rows(d8, d17, d20, d26, d29, d31, d43):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (629.91407, 2.4, (1.87554, 28.29)),  # 1
        (95.76086, 1.5, None),
        (102.90631, 10.75, (1.437, 95.1)),
        (-279.22483, 0.12, None),
        (98.72129, 8.5, (1.57897, 70.86)),  # 5
        (-1129.41148, 0.12, None),
        (72.02762, 6.324, (1.76385, 48.49)),
        (207.06809, d8, None),
        (149.1997, 0.82, (2.00093, 28.23)),
        (17.83852, 5.35, None),  # 10
        (364.44845, 0.7, (1.89999, 35.37)),
        (128.84303, 1.625, None),
        (-196.89463, 5.285, (1.88593, 20.7)),
        (-20.03927, 0.74, (1.90001, 38)),
        (71.66943, 0.375, None),  # 15
        (33.52305, 2.386, (1.84528, 22.74)),
        (111.98802, d17, None),
        (-32.74201, 0.75, (1.88817, 33.79)),
        (38.799, 2.37, (1.98595, 16.49)),
        (-2247.22674, d20, None),  # 20
        (0.0, 2.0, None),  # 21: stop
        (-181.54452, 2.5, (1.77638, 46.58)),
        (-41.19073, 0.12, None),
        (47.23074, 5.472, (1.61899, 60.42)),
        (-37.43566, 0.92, (1.95153, 20.52)),  # 25
        (-100.89222, d26, None),
        (304.87441, 3.326, (1.79846, 25.08)),
        (-37.65056, 1.0, (1.88667, 39.33)),
        (-478.89168, d29, None),
        (-175.53388, 1.0, (1.89955, 38.04)),  # 30
        (65.35907, d31, None),
        (42.11955, 7.313, (1.54876, 54.47)),
        (-87.81197, 0.13, None),
        (37.25029, 5.64, (1.55691, 44.33)),
        (-1140.95701, 0.395, None),  # 35
        (197.8869, 4.561, (1.62153, 60.33)),
        (-46.76388, 1.431, (1.71169, 38.73)),
        (24.82547, 1.534, None),
        (35.24935, 8.246, (1.53051, 77.03)),
        (-24.45944, 1.2, (1.89715, 38.29)),  # 40
        (-308.80916, 0.12, None),
        (53.5159, 2.76, (1.5367, 58.51)),
        (-407.92929, d43, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),  # 45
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
