"""Zoom projection lens, 11 elements, 62.3 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d21, d23
    1: (0.63, 9.43, 33.92, 0.01698174),
    2: (11.66, 7.89, 24.43, 0.05645953),
    3: (22.36, 9.13, 12.49, 0.01882309),
}


def rows(d5, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.7, 1.88, 1.6195),  # 1
        (41.16, 0.63, None),
        (-322.5, 1.67, 1.72),
        (28.51, 0.63, None),
        (0.0, d5, None),  # 5
        (23.88, 5.65, 1.4931),
        (-83.13, 0.74, None),
        (28.36, 3.7, 1.4931),
        (243.43, 1.26, None),
        (25.0, 3.49, 1.4931),  # 10
        (102.83, 1.83, None),
        (-40.71, 5.55, 1.85),
        (19.94, 3.74, None),
        (60.29, 3.62, 1.6195),
        (-41.85, d15, None),  # 15
        (-20.2, 2.09, 1.7725),
        (72.53, 2.15, None),
        (70.22, 4.08, 1.6129),
        (-73.72, 2.74, None),
        (112.88, 4.18, 1.6129),  # 20
        (-174.42, d21, None),
        (0.0, 3.14, 1.5168),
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
