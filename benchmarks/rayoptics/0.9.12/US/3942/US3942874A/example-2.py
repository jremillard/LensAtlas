"""Zoom lens, 6 elements, 1 to 1.217 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d12
    1: (5.497, 0.058, 0.8443147),
    2: (5.011, 0.545, 0.8603098),
    3: (4.524, 1.032, 0.8853836),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (14.316, 0.286, 1.589),  # 1
        (1.96, d2, None),
        (5.234, 0.458, 1.589),
        (-7.49, d4, None),
        (2.434, 0.344, 1.589),  # 5
        (33.38, 0.014, None),
        (1.507, 0.558, 1.589),
        (0.0, 0.106, None),
        (-5.485, 0.573, 1.785),
        (0.888, 0.129, None),  # 10
        (3.8, 0.315, 1.691),
        (-1.722, d12, None),  # 12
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
