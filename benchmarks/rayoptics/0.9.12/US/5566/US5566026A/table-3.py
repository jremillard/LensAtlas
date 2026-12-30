"""Zoom lens, 11 elements, 39.5 to 136 mm, f/4 to 10.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.808, 9.395, 8.502),
    2: (9.423, 3.78, 30.074),
    3: (12.203, 1.0, 59.006),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-25.509, 1.5, 1.84666),  # 1
        (-49.004, 0.15, None),
        (-64.874, 3.6, 1.497),
        (-24.98, 0.15, None),
        (29.518, 3.7, 1.497),  # 5
        (-116.064, d6, None),
        (-29.79, 1.0, 1.7725),
        (12.022, 3.0, 1.74077),
        (-176.144, 9.75, None),
        (47.826, 2.65, 1.497),  # 10
        (-80.926, 0.15, None),
        (44.171, 4.25, 1.51728),
        (-10.227, 1.2, 1.84666),
        (-16.557, d14, None),
        (-44.973, 3.21, 1.80518),  # 15
        (-16.78, 0.15, None),
        (-23.23, 1.2, 1.7725),
        (93.346, 4.9, None),
        (-11.412, 1.5, 1.7725),
        (-43.98, d20, None),  # 20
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
