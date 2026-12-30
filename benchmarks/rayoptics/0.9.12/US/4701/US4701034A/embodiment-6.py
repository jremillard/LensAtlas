"""Zoom lens, 13 elements, 14 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (0.6, 14.1628, 2.769, 23.311071),
    2: (8.158, 4.601, 4.81, 23.273262),
    3: (13.563, 3.099, 0.854, 23.327226),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (73.7446, 1.16, 1.80518),  # 1
        (29.0371, 7.3, 1.6228),
        (-142.5789, 0.17, None),
        (29.7376, 5.6, 1.62012),
        (187.5263, d5, None),  # 5
        (761.2471, 1.04, 1.734),
        (12.6032, 3.95, None),
        (-19.9311, 1.04, 1.6935),
        (14.431, 3.1, 1.84666),
        (-537.6964, d10, None),  # 10
        (-23.9031, 1.0, 1.6968),
        (-49.2275, d12, None),
        (83.5278, 2.6697, 1.734),
        (-26.0629, 0.6362, None),
        (0.0, 2.0, None),  # 15
        (22.691, 3.105, 1.6968),
        (205.0173, 1.299, None),
        (-23.8698, 1.0, 1.84666),
        (-199.2548, 8.6005, None),
        (152.2247, 1.0, 1.80518),  # 20
        (26.2448, 1.9319, None),
        (120.3715, 4.7975, 1.56873),
        (-19.9767, 0.1342, None),
        (23.9392, 4.6311, 1.48749),
        (-72.0532, d25, None),  # 25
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
