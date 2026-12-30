"""Reproduction lens, 8 elements, 141 to 134.8 mm, f/11 to 10.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15, d17
    1: (2.6, 22.0, 47.41, 0.01014299),
    2: (6.03, 18.81, 47.18, -0.004808395),
}


def rows(d4, d11, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (21.09, 4.41, 1.5407),  # 1
        (-86.1, 2.6, 1.805),
        (24.99, 1.3, None),
        (0.0, d4, None),
        (19.07, 7.0, 1.5111),  # 5
        (-22.21, 2.2, 1.805),
        (-56.68, 12.55, None),
        (103.13, 6.55, 1.74),
        (-44.0, 1.91, None),
        (-15.88, 3.5, 1.805),  # 10
        (202.87, d11, None),
        (-43.15, 2.01, 1.7883),
        (863.09, 1.01, None),
        (84.49, 5.03, 1.5927),
        (-68.99, d15, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, d17, None),  # 17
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
