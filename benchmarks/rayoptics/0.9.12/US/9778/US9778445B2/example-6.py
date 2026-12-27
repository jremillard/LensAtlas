"""US9778445B2/example-6: zoom lens, 26 elements, 11.537 to 417.544 mm, f/2.76 to 6.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d17, d26, d31
    1: (11.537, 2.76, 2.073, 76.524, 3.0, 55.047),
    2: (44.323, 3.35, 40.347, 38.25, 16.13, 41.917),
    3: (417.544, 6.3, 77.404, 1.193, 34.132, 23.915),
}


def rows(d8, d17, d26, d31):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.4694, 2.01, (1.58228, 61.48)),  # 1
        (52.25773, 15.6, (1.497, 81.54)),
        (-591.25598, 0.1, None),
        (75.17299, 2.013, (1.70002, 49.85)),
        (42.39625, 15.305, (1.497, 81.54)),  # 5
        (-314.34196, 0.774, None),
        (-263.0952, 2.0, (1.69999, 56.5)),
        (191.30947, d8, None),
        (-182.82925, 1.0, (1.80001, 48)),
        (41.39942, 2.676, None),  # 10
        (-58.30015, 1.0, (1.80001, 48)),
        (60.01798, 0.2, None),
        (43.56186, 5.917, (1.78226, 25.89)),
        (-26.69984, 0.81, (1.54603, 58.18)),
        (68.4787, 1.786, None),  # 15
        (-47.83142, 0.938, (1.78305, 49.69)),
        (93.99119, d17, None),
        (296.78033, 5.923, (1.56793, 55.91)),
        (-15.61915, 1.0, (1.9, 38)),
        (-50.82936, 0.522, None),  # 20
        (927.95754, 4.74, (1.67995, 49.69)),
        (-26.10032, 0.1, None),
        (64.77623, 4.246, (1.61644, 62.09)),
        (-29.13696, 0.8, (1.90001, 37.87)),
        (-164.42336, 3.0, None),  # 25
        (0.0, d26, None),  # 26: stop
        (-55.99754, 1.167, (1.87426, 33.39)),
        (82.82984, 0.726, None),
        (-52.34721, 3.748, (1.80174, 24.91)),
        (-16.48287, 0.81, (1.67495, 57.69)),  # 30
        (147639.53693, d31, None),
        (25.85714, 6.168, (1.497, 81.54)),
        (-189.98598, 0.1, None),
        (38.09866, 1.0, (1.80001, 39.67)),
        (18.28098, 7.414, (1.497, 81.54)),  # 35
        (-57.66796, 0.895, None),
        (-35.29051, 0.878, (1.59937, 64.71)),
        (-136.22544, 3.5, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 3.5, None),  # 40
        (22.149, 5.552, (1.48, 58.75)),
        (-29.42124, 0.81, (1.61822, 61.81)),
        (187.64728, 3.227, None),
        (192.60771, 0.8, (1.7167, 55.66)),
        (9.69194, 4.467, (1.47999, 58.75)),  # 45
        (101.61626, 5.0, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 11.838, None),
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
