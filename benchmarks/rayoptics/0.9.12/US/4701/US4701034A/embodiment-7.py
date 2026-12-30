"""Zoom lens, 14 elements, 14 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.6, 13.8889, 3.0371, 23.461465),
    2: (8.068, 4.363, 5.106, 23.451749),
    3: (13.415, 3.225, 0.854, 23.492752),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (73.4599, 1.16, 1.80518),  # 1
        (29.7582, 7.3, 1.6228),
        (-143.3946, 0.17, None),
        (29.8304, 5.6, 1.62012),
        (193.5783, d5, None),  # 5
        (-249.6054, 1.04, 1.734),
        (13.429, 3.95, None),
        (-22.319, 1.04, 1.6935),
        (13.6545, 3.1, 1.84666),
        (395.1326, d10, None),  # 10
        (-29.612, 1.0, 1.6968),
        (-74.5434, d12, None),
        (103.8661, 2.6656, 1.72916),
        (-26.8147, 0.5983, None),
        (0.0, 2.0, None),  # 15
        (24.1544, 3.7803, 1.6968),
        (586.5944, 1.2984, None),
        (-21.4118, 1.0, 1.84666),
        (-175.553, 6.6556, None),
        (78.7259, 1.0, 1.80518),  # 20
        (33.7443, 1.9815, None),
        (-76.7912, 3.8, 1.48749),
        (-17.6494, 0.1342, None),
        (51.5682, 3.0, 1.48749),
        (-54.5234, 0.15, None),  # 25
        (33.6811, 3.7439, 1.48749),
        (306.4734, d27, None),  # 27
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
