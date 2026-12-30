"""Microscope objective 40x NA 0.93, 13 elements, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d13, d16, d20, d21
    1: (0.805, 0.843, 0.414, 0.17),
    2: (0.33, 1.318, 0.453, 0.11),
    3: (1.318, 0.33, 0.375, 0.23),
}


def rows(d13, d16, d20, d21):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (8.7132, 3.264, 1.7434),  # 1
        (-14.1964, 2.201, 1.72407),
        (4.5196, 2.818, None),
        (-8.1177, 2.037, 1.64132),
        (11.5061, 4.515, 1.49846),  # 5
        (-12.674, 0.406, None),
        (25.4706, 4.568, 1.43986),
        (-8.5096, 1.55, 1.48915),
        (12.0308, 6.101, 1.43986),
        (-12.6709, 0.3, None),  # 10
        (9.9326, 6.023, 1.43986),
        (-19.8789, 1.5, 1.61664),
        (140.6354, d13, None),
        (17.8903, 3.454, 1.43986),
        (-13.572, 1.2, 1.64132),  # 15
        (40.3151, d16, None),
        (5.4671, 2.347, 1.57098),
        (8.1942, 0.2, None),
        (3.2763, 3.421, 1.77621),
        (2.9988, d20, None),  # 20
        (0.0, d21, 1.52626),
        (0.0, 0.0, None),  # 22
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
