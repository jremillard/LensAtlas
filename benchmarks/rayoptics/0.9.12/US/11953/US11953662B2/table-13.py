"""US11953662B2/table-13: zoom lens, 19 elements, 68.47 to 155.16 mm, f/4.6 to 5.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d5, d16, d22, d27, d31, d35, d37
    1: (68.47, 4.6, 2.367, 29.573, 18.383, 3.798, 22.5, 39.06, 1.00398),
    2: (135.0, 5.3, 36.943, 14.613, 19.474, 6.767, 19.532, 52.929, 0.999411),
    3: (291.36, 5.9, 71.763, 1.5, 23.263, 6.039, 20.259, 62.253, 0.998361),
    4: (64.15, 4.6, 2.367, 29.573, 18.383, 4.969, 21.329, 39.06, -4.741687),
    5: (110.32, 5.3, 36.943, 14.613, 19.474, 10.324, 15.974, 52.929, -17.471413),
    6: (155.16, 5.6, 71.763, 1.5, 23.263, 19.039, 7.259, 62.253, -47.158393),
}


def rows(d5, d16, d22, d27, d31, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.594, 5.4, (1.48749, 70.2)),  # 1
        (1153.187, 0.2, None),
        (116.48, 1.95, (1.8044, 39.6)),
        (60.171, 7.7, (1.497, 81.6)),
        (-1472.922, d5, None),  # 5
        (-198.519, 0.96, (1.788, 47.4)),
        (34.444, 0.569, None),
        (34.438, 3.2, (1.70154, 41.2)),
        (188.94, 5.583, None),
        (0.0, 2.7, (1.57501, 41.5)),  # 10
        (-81.923, 3.405, None),
        (-112.903, 1.2, (1.755, 52.3)),
        (26.842, 3.0, (1.80518, 25.4)),
        (74.697, 2.99, None),
        (-44.619, 1.2, (1.618, 63.4)),  # 15
        (-210.295, d16, None),
        (0.0, 1.8, None),  # 17: stop
        (147.63, 3.5, (1.804, 46.5)),
        (-88.237, 0.2, None),
        (43.827, 6.2, (1.497, 81.6)),  # 20
        (-49.668, 1.2, (2.001, 29.1)),
        (-434.943, d22, None),
        (56.044, 1.2, (2.001, 29.1)),
        (29.26, 5.7, (1.53775, 74.7)),
        (-289.914, 0.2, None),  # 25
        (52.059, 3.2, (1.881, 40.1)),
        (960.95, d27, None),
        (467.96, 2.13, (1.84666, 23.8)),
        (-68.78, 1.98, None),
        (-70.216, 0.8, (1.7725, 49.6)),  # 30
        (29.2, d31, None),
        (-24.565, 1.3, (1.61272, 58.7)),
        (-51.646, 0.2, None),
        (95.92, 3.4, (1.48749, 70.2)),
        (-78.071, d35, None),  # 35
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d37, None),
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
    # From surface 35, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[34:-1])
    )
print(json.dumps(out))
