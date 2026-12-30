"""Zoom lens, 8 elements, 68.2 to 36 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (1.9, 66.222507),
    2: (38.67, 46.10695),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (918.0, 3.5, 1.7495),  # 1
        (-159.54, 0.1, None),
        (-3589.0, 2.0, 1.757),
        (25.09, 9.26, None),
        (29.92, 3.5, 1.8082),  # 5
        (41.8, d6, None),
        (60.73, 3.0, 1.67),
        (-172.17, 0.15, None),
        (23.83, 6.3, 1.67),
        (-46.21, 1.5, 1.7495),  # 10
        (124.38, 4.01, None),
        (-97.16, 1.5, 1.8052),
        (22.64, 3.5, None),
        (261.9, 3.5, 1.7495),
        (-32.28, d15, None),  # 15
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
print(json.dumps(out))
