"""US9778445B2/example-4: zoom lens, 26 elements, 11.737 to 424.836 mm, f/2.61 to 6.54. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d17, d26, d31
    1: (11.737, 2.61, 2.894, 72.65, 3.0, 47.052),
    2: (45.089, 3.61, 37.512, 38.032, 15.943, 34.109),
    3: (424.836, 6.54, 74.131, 1.413, 35.48, 14.572),
}


def rows(d8, d17, d26, d31):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.54033, 2.01, (1.58821, 60.73)),  # 1
        (52.42394, 14.955, (1.497, 81.54)),
        (-633.69949, 0.1, None),
        (75.38537, 2.0, (1.70001, 49.65)),
        (42.7962, 14.692, (1.497, 81.54)),  # 5
        (-314.78656, 1.082, None),
        (-268.03251, 2.0, (1.68652, 57.17)),
        (184.93173, d8, None),
        (-235.72782, 1.0, (1.79999, 48)),
        (45.45757, 2.943, None),  # 10
        (-64.7017, 1.0, (1.80001, 48)),
        (61.71493, 0.2, None),
        (44.96674, 6.265, (1.77505, 26.25)),
        (-29.26227, 0.81, (1.54582, 65.94)),
        (80.30118, 1.931, None),  # 15
        (-50.61195, 0.811, (1.8, 48)),
        (94.36966, d17, None),
        (135.76183, 5.903, (1.56769, 55.95)),
        (-16.01208, 1.0, (1.90001, 36)),
        (-52.86444, 4.295, None),  # 20
        (1075.10458, 4.798, (1.68378, 44.48)),
        (-27.4521, 0.1, None),
        (61.06515, 5.032, (1.60626, 63.65)),
        (-28.12944, 0.8, (1.90001, 36.32)),
        (-184.1891, 3.0, None),  # 25
        (0.0, d26, None),  # 26: stop
        (-66.44183, 1.624, (1.9, 35.14)),
        (56.87833, 0.829, None),
        (-53.61995, 3.771, (1.78799, 25.6)),
        (-13.96524, 0.81, (1.68592, 57.2)),  # 30
        (115.84133, d31, None),
        (25.74427, 6.07, (1.497, 81.54)),
        (-127.27458, 0.1, None),
        (32.48971, 1.0, (1.80001, 46.82)),
        (15.84736, 8.071, (1.497, 81.54)),  # 35
        (-34.20556, 0.443, None),
        (-29.31621, 0.946, (1.75908, 52.09)),
        (-166.97844, 0.11, None),
        (26.21151, 5.603, (1.47999, 58.75)),
        (-37.26666, 2.922, (1.47999, 58.75)),  # 40
        (44.46866, 3.5, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 3.975, None),
        (52.16868, 2.213, (1.74368, 53.63)),
        (10.02508, 6.01, (1.47999, 58.75)),  # 45
        (99.9964, 5.0, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 14.467, None),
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
