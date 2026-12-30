"""Zoom lens, 14 elements, 30 to 107.09 mm, f/4.11 to 5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d25, d31
    1: (2.0, 9.6995, 15.9954, 0.51072),
    2: (20.6855, 5.0515, 21.4733, 0.511572),
    3: (26.3023, 1.5, 28.9089, 0.512224),
}


def rows(d5, d12, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (227.3101, 1.62, 1.5168),  # 1
        (-227.3101, 4.72, None),
        (39.0309, 0.8, 1.7847),
        (27.4849, 3.0, 1.49782),
        (-296.1941, d5, None),  # 5
        (176.029, 0.8, 1.6968),
        (23.2355, 1.15, None),
        (-31.8792, 0.8, 1.6968),
        (18.2337, 1.96, 1.84666),
        (-194.396, 1.0, None),  # 10
        (-17.427, 0.8, 1.72916),
        (-262.9406, d12, None),
        (0.0, 0.5, None),
        (148.4542, 2.17, 1.603),
        (-21.3098, 0.1, None),  # 15
        (21.4676, 3.22, 1.497),
        (-15.4535, 0.8, 1.80384),
        (86.3565, 0.1, None),
        (14.5468, 2.7, 1.618),
        (-94.3058, 8.91, None),  # 20
        (-30.7082, 0.89, 1.744),
        (7.282, 3.5, 1.61293),
        (-16.5601, 1.29, None),
        (-8.409, 1.01, 1.755),
        (-13.6611, d25, None),  # 25
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
