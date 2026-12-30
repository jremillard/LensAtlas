"""Zoom lens, 7 elements, 10 to 20 mm, f/4 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (14.422, 7.096, 1.18328),
    2: (6.752, 10.225, 1.166511),
    3: (1.0, 14.918, 1.11478),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (33.9736, 1.0, 1.7725),  # 1
        (8.7883, 3.3864, None),
        (-19.3166, 1.0, 1.7725),
        (-45.3282, 0.4463, None),
        (18.6458, 1.9, 1.80518),  # 5
        (55.1394, d6, None),
        (0.0, 0.2, None),
        (23.7703, 1.9, 1.757),
        (-23.9609, 0.2, None),
        (8.1363, 3.4137, 1.57309),  # 10
        (-15.226, 3.7917, 1.80518),
        (6.0181, 4.6489, None),
        (21.1582, 1.9, 1.7725),
        (-37.9616, d14, None),
        (0.0, 0.6, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
