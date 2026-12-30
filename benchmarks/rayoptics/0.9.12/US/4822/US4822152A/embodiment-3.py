"""Zoom lens, 12 elements, 39.5 to 100.8 mm, f/4.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d23
    1: (0.649, 9.397, 19.718, 8.763458),
    2: (6.461, 7.647, 10.224, 27.42467),
    3: (13.086, 5.53, 2.222, 56.17473),
}


def rows(d5, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (704.21, 1.034, 1.84666),  # 1
        (55.01, 2.914, 1.691),
        (483.967, 0.048, None),
        (39.471, 3.279, 1.53172),
        (-144.953, d5, None),  # 5
        (-38.351, 1.142, 1.7865),
        (15.821, 2.882, 1.80518),
        (60.536, 1.97, None),
        (-41.166, 1.139, 1.726),
        (-44.549, d10, None),  # 10
        (0.0, 1.936, None),
        (113.494, 2.601, 1.66998),
        (-40.273, 0.08, None),
        (15.651, 3.5, 1.5725),
        (-84.039, 0.94, None),  # 15
        (-43.748, 1.666, 1.80518),
        (17.703, 2.414, None),
        (41.785, 3.31, 1.56732),
        (-28.109, d19, None),
        (-36.261, 3.907, 1.76182),  # 20
        (-19.227, 3.003, None),
        (-16.57, 1.196, 1.7865),
        (-7206.869, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
