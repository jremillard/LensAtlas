"""Zoom lens, 11 elements, 1 to 12.05 mm, f/1.85 to 2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d23
    1: (0.16, 4.4, 1.98, 1.573717),
    2: (2.68, 1.88, 0.97, 2.583255),
    3: (4.36, 0.2, 1.27, 2.282895),
}


def rows(d5, d11, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (12.67, 0.3, 1.84666),  # 1
        (5.347, 1.36, 1.51633),
        (-19.569, 0.04, None),
        (4.738, 0.7, 1.72),
        (17.689, d5, None),  # 5
        (12.908, 0.16, 1.7725),
        (1.174, 0.6, None),
        (-2.249, 0.14, 1.6968),
        (2.823, 0.06, None),
        (2.539, 0.45, 1.84666),  # 10
        (-29.012, d11, None),
        (0.0, 0.3, None),
        (4.647, 0.61, 1.51742),
        (-3.964, 0.22, None),
        (-2.404, 0.2, 1.7725),  # 15
        (-3.176, d16, None),
        (4.592, 0.16, 1.84666),
        (2.128, 0.71, 1.51633),
        (-6.021, 0.03, None),
        (5.369, 0.51, 1.51633),  # 20
        (-15.987, 1.01, None),
        (0.0, 1.01, 1.51633),
        (0.0, d23, None),  # 23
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
