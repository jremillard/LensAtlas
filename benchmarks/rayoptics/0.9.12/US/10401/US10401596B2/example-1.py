"""Projection zoom lens, 30 elements, 13.842 to 17.46 mm, f/2.422 to 2.597. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 48
EPD = 0.69  # no value depends on it

POSITIONS = {  # d35, d41, d47, d60
    1: (34.762, 29.825, 28.215, 2.0),
    2: (33.7, 17.159, 32.565, 11.378),
    3: (34.093, 2.0, 35.606, 23.102),
}


def rows(d35, d41, d47, d60):
    """Surfaces 1 to 67: radius (0 is flat), thickness, index."""
    return [
        (90.156, 7.6, 1.6968),  # 1
        (68.942, 8.958, None),
        (77.372, 6.3, 1.80518),
        (57.955, 10.706, None),
        (75.518, 15.482, 1.834),  # 5
        (189.215, 0.3, None),
        (46.826, 3.6, 1.95375),
        (28.471, 8.916, None),
        (45.662, 2.2, 1.91082),
        (22.315, 13.086, None),  # 10
        (-47.332, 1.7, 1.8061),
        (96.443, 18.541, None),
        (-185.734, 6.284, 1.72916),
        (-50.205, 23.295, None),
        (72.913, 5.079, 1.80518),  # 15
        (-121.426, 25.611, None),
        (-36.074, 2.0, 1.90366),
        (96.763, 2.021, None),
        (116.4, 10.344, 1.437),
        (-33.431, 0.3, None),  # 20
        (56.049, 10.256, 1.437),
        (-65.165, 0.3, None),
        (130.344, 2.1, 1.90366),
        (40.534, 1.933, None),
        (38.243, 12.73, 1.437),  # 25
        (-91.524, 0.3, None),
        (55.866, 8.143, 1.497),
        (-194.707, 5.8, None),
        (-42.901, 2.3, 1.62004),
        (49.126, 20.624, None),  # 30
        (153.059, 9.514, 1.80518),
        (-110.889, 28.879, None),
        (45.9, 10.135, 1.80518),
        (84.076, 8.021, None),
        (0.0, d35, None),  # 35
        (-56.931, 6.217, 1.80518),
        (-38.496, 3.351, None),
        (-29.989, 2.6, 1.59282),
        (-4276.234, 16.378, None),
        (-156.933, 10.482, 1.48749),  # 40
        (-38.163, d41, None),
        (19560.343, 5.284, 1.90366),
        (-88.5, 5.676, None),
        (-46.639, 2.4, 1.80518),
        (-104.689, 1.552, None),  # 45
        (-245.541, 6.925, 1.5168),
        (-48.173, d47, None),
        (0.0, 6.255, None),
        (-35.312, 1.8, 1.72916),
        (137.215, 19.192, None),  # 50
        (-114.804, 7.477, 1.437),
        (-43.162, 0.3, None),
        (68.354, 11.66, 1.437),
        (-66.136, 0.3, None),
        (174.756, 8.314, 1.497),  # 55
        (-77.968, 4.243, None),
        (-55.771, 2.4, 1.6968),
        (65.246, 2.619, None),
        (80.585, 11.044, 1.497),
        (-73.27, d60, None),  # 60
        (89.211, 6.565, 1.497),
        (31066.445, 14.31, None),
        (0.0, 85.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 65
        (0.0, 1.0, None),
        (0.0, 0.5, None),  # 67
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
