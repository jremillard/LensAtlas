"""US11947093B2/example-6: zoom lens, 26 elements, 8.294 to 309.006 mm, f/1.96 to 5.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, d8, d18, d21, d31, d36, d46
    1: (8.294, 1.96, 0.8, 48.735, 7.381, 1.242, 25.245, 9.432),
    2: (159.661, 2.84, 50.894, 5.319, 0.703, 1.242, 25.245, 9.432),
    3: (16.052, 3.81, 0.8, 48.735, 7.381, 14.677, 2.081, 19.162),
    4: (309.006, 5.51, 50.894, 5.319, 0.703, 14.677, 2.081, 19.162),
}


def rows(d8, d18, d21, d31, d36, d46):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (582.7749, 2.0, (1.80518, 25.42)),  # 1
        (93.75197, 3.879, None),
        (140.50541, 8.598, (1.43875, 94.94)),
        (-200.93781, 0.12, None),
        (77.70193, 8.885, (1.497, 81.54)),  # 5
        (-643.56092, 0.12, None),
        (60.02602, 5.488, (1.76385, 48.49)),
        (157.7865, d8, None),
        (245.11395, 0.8, (2.00069, 25.46)),
        (16.46347, 3.184, None),  # 10
        (77.98715, 0.8, (1.99869, 20.36)),
        (35.01673, 1.608, None),
        (1171.33213, 6.287, (1.99833, 15.08)),
        (-14.4718, 0.81, (1.96218, 31.78)),
        (79.86004, 0.12, None),  # 15
        (25.30421, 3.84, (1.66271, 33.06)),
        (-102.18023, 0.8, (1.99779, 15.77)),
        (134.8622, d18, None),
        (-28.23569, 1.578, (1.99999, 15.2)),
        (-16.8191, 0.81, (1.98093, 29.82)),  # 20
        (-131.64403, d21, None),
        (0.0, 1.513, None),  # 22: stop
        (3679.6071, 2.876, (1.76955, 50.88)),
        (-34.40177, 0.12, None),
        (49.25156, 5.861, (1.4965, 67.28)),  # 25
        (-29.69617, 1.0, (1.99838, 25.21)),
        (-141.06299, 10.53, None),
        (95.72972, 7.071, (1.59712, 45.82)),
        (-26.8357, 0.295, None),
        (-26.26195, 1.0, (1.52108, 61.18)),  # 30
        (-74.37513, d31, None),
        (-4800.71696, 0.8, (1.82767, 40.98)),
        (262.10844, 1.566, None),
        (-79.73408, 0.81, (1.86657, 41.22)),
        (30.5531, 2.36, (1.87541, 21.23)),  # 35
        (53.98363, d36, None),
        (96.70637, 7.813, (1.72547, 33.64)),
        (-62.35817, 0.12, None),
        (90.09957, 8.346, (1.48749, 70.24)),
        (-54.9705, 0.8, (1.91574, 30.47)),  # 40
        (-104.00446, 0.77, None),
        (53.68669, 12.402, (1.497, 81.54)),
        (-50.1068, 1.699, (1.99996, 25.86)),
        (130.70787, 0.851, None),
        (143.11107, 4.601, (1.43003, 90.76)),  # 45
        (-71.86225, d46, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.485, None),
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
