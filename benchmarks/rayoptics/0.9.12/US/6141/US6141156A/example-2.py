"""Zoom lens, 17 elements, 82 to 390 mm, f/4.61 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d20, d25, d28
    1: (8.15314, 26.53641, 5.17532, 37.32014, 27.02506, 41.291005),
    2: (43.69737, 14.62007, 17.09165, 28.46874, 16.43257, 60.735046),
    3: (60.26527, 3.21361, 28.49811, 32.28053, 1.12113, 72.235052),
}


def rows(d5, d13, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (126.82, 3.7, 1.805182),  # 1
        (80.1823, 11.0, 1.49782),
        (-1906.3761, 0.2, None),
        (115.5621, 7.3, 1.49782),
        (-1153.4648, d5, None),  # 5
        (-436.3402, 3.9, 1.805182),
        (-55.7552, 1.8, 1.796681),
        (147.3405, 3.995, None),
        (-117.2946, 1.7, 1.64),
        (38.7302, 3.7, 1.80384),  # 10
        (97.3804, 5.6009, None),
        (-72.4513, 2.0, 1.796681),
        (-196.7135, d13, None),
        (86.244, 4.7, 1.48749),
        (-172.9919, 0.2, None),  # 15
        (81.6223, 5.5, 1.48749),
        (-58.9591, 2.0, 1.79631),
        (-92.5276, d18, None),
        (-55.9302, 1.5, 1.5168),
        (-957.9031, d20, None),  # 20
        (122.1647, 5.4, 1.48749),
        (-30.9644, 2.0, 1.805182),
        (-54.5251, 0.2, None),
        (64.9078, 3.5, 1.5168),
        (-163.7957, d25, None),  # 25
        (-76.7651, 1.5, 1.796681),
        (25.8257, 4.0, 1.805182),
        (74.7821, d28, None),  # 28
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
