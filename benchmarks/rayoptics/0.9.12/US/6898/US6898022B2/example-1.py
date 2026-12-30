"""Camera lens, 5 elements, 19.8 to 24.197 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.99  # no value depends on it

POSITIONS = {  # d4, d9
    1: (3.45, 25.79367),
    2: (5.09, 24.31773),
    3: (2.11, 27.26747),
}


def rows(d4, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, 9.26, None),  # 1
        (-13.703, 3.24, 1.48749),
        (13.703, 2.5, 1.8061),
        (25.201, d4, None),
        (0.0, 3.0, 1.7725),  # 5
        (-21.275, 0.2, None),
        (24.055, 4.94, 1.72916),
        (-14.353, 1.7, 1.84666),
        (-79.774, d9, None),  # 9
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
print(json.dumps(out))
