"""Zoom lens, 21 elements, 45.07 to 91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d25, d39
    1: (1.55, 35.84483, 39.88684),
    2: (10.38741, 20.91735, 45.94803),
    3: (18.80265, 2.17103, 56.27258),
}


def rows(d17, d25, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (224.56391, 2.67, 1.48915),  # 1
        (75.94191, 14.07, None),
        (-125.16421, 3.7, 1.85504),
        (-71.46367, 0.125, None),
        (152.86189, 1.52, 1.85649),  # 5
        (32.40406, 6.55, 1.85504),
        (85.97383, 6.87, None),
        (-46.62708, 1.73, 1.80642),
        (-244.4857, 2.2, 1.81266),
        (-165.82221, 1.4, None),  # 10
        (197.72645, 5.6, 1.80811),
        (-150.72018, 0.14, None),
        (489.96934, 1.56, 1.81266),
        (48.00195, 10.3, 1.69401),
        (-95.70508, 0.14, None),  # 15
        (74.09217, 4.6, 1.62033),
        (493.4764, d17, None),
        (0.0, 0.95, None),
        (-173.57707, 1.59, 1.70557),
        (54.15513, 6.787, None),  # 20
        (-40.34047, 1.51, 1.6052),
        (79.44781, 6.5, 1.855),
        (-121.32492, 1.23, None),
        (-277.97065, 1.75, 1.81266),
        (-1830.78335, d25, None),  # 25
        (0.0, 1.0, None),
        (621.53546, 5.0, 1.49845),
        (-71.11105, 0.18, None),
        (101.6881, 9.87, 1.49845),
        (-50.21879, 1.65, 1.80642),  # 30
        (-226.98033, 0.195, None),
        (44.12738, 7.27, 1.49845),
        (284.21799, 25.647, None),
        (89.43694, 1.71, 1.7231),
        (38.94768, 9.57, None),  # 35
        (74.54695, 3.77, 1.88815),
        (-71.28775, 3.92, None),
        (-42.02146, 1.7, 1.82017),
        (-202.8923, d39, None),  # 39
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
