"""Zoom lens, 6 elements, 1 to 1.216 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d12
    1: (5.452, 0.05, 0.7271974),
    2: (4.956, 0.547, 0.7372668),
    3: (4.459, 1.043, 0.7547974),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (13.048, 0.255, 1.589),  # 1
        (2.107, d2, None),
        (5.226, 0.454, 1.589),
        (-7.48, d4, None),
        (2.282, 0.369, 1.589),  # 5
        (31.295, 0.014, None),
        (1.412, 0.496, 1.589),
        (0.0, 0.099, None),
        (-5.555, 0.638, 1.785),
        (0.755, 0.135, None),  # 10
        (3.444, 0.284, 1.691),
        (-1.376, d12, None),  # 12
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
