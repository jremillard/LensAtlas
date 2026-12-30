"""Zoom lens, 14 elements, 14 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.6, 14.0324, 2.3119, 23.302107),
    2: (8.038, 5.201, 3.735, 23.271857),
    3: (13.37, 2.643, 0.854, 23.373749),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (73.1407, 1.16, 1.80518),  # 1
        (29.2813, 7.3, 1.6228),
        (-142.5699, 0.17, None),
        (29.4855, 5.6, 1.62012),
        (188.5203, d5, None),  # 5
        (-2148.9531, 1.04, 1.734),
        (12.7344, 3.95, None),
        (-19.2458, 1.04, 1.6935),
        (14.4976, 3.1, 1.84666),
        (-336.4032, d10, None),  # 10
        (-21.0833, 1.0, 1.6968),
        (-51.2968, d12, None),
        (103.8053, 2.6678, 1.72916),
        (-34.5149, 0.6169, None),
        (0.0, 2.0, None),  # 15
        (52.1018, 3.3386, 1.6968),
        (-58.1766, 0.15, None),
        (30.8549, 3.0, 1.6968),
        (90.7813, 1.3, None),
        (-24.0593, 1.0, 1.84666),  # 20
        (-184.3586, 5.8297, None),
        (136.6332, 1.0, 1.80518),
        (27.4732, 1.9396, None),
        (178.2704, 4.7972, 1.56873),
        (-19.8353, 0.1342, None),  # 25
        (27.9084, 4.6096, 1.48749),
        (-64.6149, d27, None),  # 27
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
