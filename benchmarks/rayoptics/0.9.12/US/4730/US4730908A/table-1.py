"""Wide zoom lens, f = 6.25 to 38.6047 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d10, d20, d27, d34
    1: (8.8446, 0.3507, 29.8909, 2.506),
    2: (1.7793, 26.6507, 3.5909, 9.5713),
    3: (0.6866, 29.8507, 0.3909, 10.664),
}


def rows(d10, d20, d27, d34):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (116.91571, 1.6, 1.804),  # 1
        (60.22296, 10.3, None),
        (270.55848, 6.4, 1.80518),
        (-180.80755, 0.1, None),
        (1067.07552, 1.4, 1.64),  # 5
        (60.83385, 10.0, None),
        (-63.7058, 1.3, 1.7725),
        (92.66526, 1.5, None),
        (191.42656, 2.7, 1.80518),
        (1311.52, d10, None),  # 10
        (353.93942, 5.4, 1.64),
        (-73.36577, 0.1, None),
        (2684.5657, 4.4, 1.62041),
        (-58.54192, 1.2, 1.80518),
        (-454.01265, 0.1, None),  # 15
        (108.09519, 1.2, 1.80518),
        (67.62874, 7.0, 1.62041),
        (-76.43509, 0.1, None),
        (36.60565, 6.0, 1.64),
        (147.96906, d20, None),  # 20
        (46.79127, 1.0, 1.7725),
        (15.00051, 2.9, None),
        (75.16383, 0.9, 1.7725),
        (32.21611, 3.9, None),
        (-14.24608, 0.9, 1.7725),  # 25
        (-45.67613, 2.6, 1.92286),
        (-24.3433, d27, None),
        (-59.93984, 2.7, 1.48749),
        (-26.11928, 0.1, None),
        (35.32509, 3.8, 1.64),  # 30
        (-33.35128, 0.75, 1.80518),
        (-47.37306, 0.1, None),
        (20.4624, 3.1, 1.48749),
        (31.02119, d34, None),
        (-24.22774, 2.9, 1.80518),  # 35
        (-14.49257, 0.8, 1.62041),
        (50.06844, 6.7, None),
        (67.97868, 4.0, 1.6968),
        (-18.02493, 0.5, None),
        (-15.66993, 3.2, 1.80518),  # 40
        (25.2612, 1.2, None),
        (-72.36821, 2.7, 1.60311),
        (-17.61951, 0.1, None),
        (23.11986, 3.7, 1.6583),
        (-30.66395, 2.0, None),  # 45
        (0.0, 9.8, 1.695),
        (0.0, 3.0, None),
        (0.0, 3.0, 1.51633),
        (0.0, 3.4008, None),  # 49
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
