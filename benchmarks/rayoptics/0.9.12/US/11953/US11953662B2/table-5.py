"""US11953662B2/table-5: zoom lens, 20 elements, 72.08 to 155.38 mm, f/4.6 to 5.7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d26, d30, d35, d37
    1: (72.08, 4.6, 4.727, 25.708, 3.798, 24.55, 38.879, 0.999352),
    2: (135.0, 5.2, 39.306, 14.038, 6.44, 21.908, 50.549, 0.995806),
    3: (291.36, 5.8, 72.871, 2.069, 6.039, 22.308, 62.518, 1.00558),
    4: (67.02, 4.6, 4.727, 25.708, 5.058, 23.29, 38.879, -5.330347),
    5: (109.91, 5.1, 39.306, 14.038, 9.978, 18.37, 50.549, -17.369459),
    6: (155.38, 5.7, 72.871, 2.069, 18.5, 9.848, 62.518, -48.02868),
}


def rows(d5, d15, d26, d30, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.196, 5.4, (1.48749, 70.2)),  # 1
        (1048.248, 0.2, None),
        (98.354, 1.95, (1.834, 37.2)),
        (55.577, 7.7, (1.497, 81.6)),
        (535.33, d5, None),  # 5
        (-132.192, 0.96, (1.6779, 55.3)),
        (26.384, 2.55, (1.85025, 30)),
        (51.942, 3.2, None),
        (-628.205, 2.7, (1.883, 40.8)),
        (-56.093, 0.2, None),  # 10
        (337.136, 1.2, (1.83481, 42.7)),
        (23.007, 4.09, (1.74077, 27.8)),
        (73.05, 3.49, None),
        (-28.923, 1.2, (1.83481, 42.7)),
        (-98.641, d15, None),  # 15
        (0.0, 1.8, None),  # 16: stop
        (392.109, 3.0, (1.804, 46.5)),
        (-67.683, 0.2, None),
        (43.172, 6.2, (1.497, 81.6)),
        (-39.747, 1.2, (2.001, 29.1)),  # 20
        (-182.641, 19.472, None),
        (87.196, 1.2, (2.001, 29.1)),
        (36.585, 5.7, (1.497, 81.6)),
        (-77.089, 0.2, None),
        (62.514, 3.2, (1.91082, 35.2)),  # 25
        (-362.076, d26, None),
        (-2384.919, 2.13, (1.84666, 23.8)),
        (-59.225, 1.98, None),
        (-56.838, 0.8, (1.7725, 49.6)),
        (35.387, d30, None),  # 30
        (-26.929, 1.3, (1.497, 81.6)),
        (-51.275, 0.2, None),
        (50.776, 5.9, (1.57501, 41.5)),
        (-58.271, 1.2, (1.90366, 31.3)),
        (-3275.839, d35, None),  # 35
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
