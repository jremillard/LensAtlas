"""Camera lens, 9 elements, 30.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 37.001303),
    2: (11.86, 37.001569),
    3: (22.63, 37.000879),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (38.001, 3.29, 1.80518),  # 1
        (91.981, 0.1, None),
        (38.242, 1.5, 1.7725),
        (12.571, 15.0, None),
        (29.83, 6.39, 1.7725),  # 5
        (-18.128, 1.4, 1.53172),
        (71.064, 5.32, None),
        (-21.452, 1.94, 1.74),
        (44.331, 1.16, None),
        (-216.306, 3.07, 1.6968),  # 10
        (-20.697, 0.3, None),
        (49.175, 2.95, 1.7725),
        (-48.49, d13, None),
        (-127.799, 1.5, 1.8044),
        (39.069, 0.98, None),  # 15
        (60.964, 3.42, 1.58144),
        (-45.244, d17, None),  # 17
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
print(json.dumps(out))
