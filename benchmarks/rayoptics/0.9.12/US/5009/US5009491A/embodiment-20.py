"""Zoom lens, 11 elements, 9.75 to 28 mm, f/0.97 to 1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (32.016, 1.8, 0.7282278),
    2: (16.166, 9.344, 0.7283362),
    3: (2.5, 28.025, 0.7281999),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-304.151, 1.2, 1.7725),  # 1
        (48.332, 1.6, None),
        (-87.929, 1.3, 1.7725),
        (29.114, 2.8, 1.84666),
        (211.221, d5, None),  # 5
        (123.068, 2.5, 1.7725),
        (-60.33, 0.1, None),
        (34.183, 1.2, 1.84666),
        (15.079, 5.3, 1.7725),
        (-682.846, d10, None),  # 10
        (0.0, 1.5, None),
        (10.848, 5.0, 1.7725),
        (11.423, 2.7, None),
        (-35.38, 1.5, 1.7569),
        (10.433, 2.5, None),  # 15
        (-619.237, 2.1, 1.7725),
        (-16.966, 0.1, None),
        (15.257, 2.9, 1.7725),
        (-40.095, 3.2, None),
        (0.0, 4.8, 1.56883),  # 20
        (0.0, d21, None),  # 21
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
