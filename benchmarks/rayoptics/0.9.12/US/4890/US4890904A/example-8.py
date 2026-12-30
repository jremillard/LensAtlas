"""Zoom lens, 17 elements, 28.8 to 132 mm, f/4 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d21, d32
    1: (1.0, 23.5, 9.45, 37.023384),
    2: (13.5, 11.78, 4.93, 58.50768),
    3: (37.67, 3.4, 1.0, 66.333013),
}


def rows(d6, d13, d21, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (480.235, 2.3, 1.80518),  # 1
        (52.87, 6.6, None),
        (156.026, 4.99, 1.56873),
        (-245.648, 0.1, None),
        (53.012, 7.31, 1.7725),  # 5
        (-292.479, d6, None),
        (154.112, 1.6, 1.83481),
        (22.008, 4.69, None),
        (-47.597, 1.5, 1.6968),
        (22.316, 5.54, 1.80518),  # 10
        (-50.674, 0.1, None),
        (-47.317, 1.5, 1.83481),
        (618.537, d13, None),
        (-183.693, 1.84, 1.48749),
        (-108.853, 0.1, None),  # 15
        (30.106, 4.94, 1.58921),
        (-90.296, 1.46, None),
        (-33.203, 1.7, 1.84666),
        (-409.801, 0.1, None),
        (67.243, 1.61, 1.6968),  # 20
        (107.907, d21, None),
        (54.193, 2.96, 1.7725),
        (493.896, 0.1, None),
        (29.377, 12.78, 1.67),
        (-52.949, 0.73, None),  # 25
        (-66.613, 1.7, 1.834),
        (14.806, 6.56, 1.51112),
        (-64.852, 0.1, None),
        (88.74, 3.54, 1.68893),
        (-40.359, 1.8, None),  # 30
        (-18.936, 1.5, 1.83481),
        (-86.903, d32, None),  # 32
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
