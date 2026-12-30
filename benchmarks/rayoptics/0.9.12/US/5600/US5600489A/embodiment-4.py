"""Zoom lens for a copying machine, 6 elements, 209.6 to 185.5 mm, f/7 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (1.671, 4.684, 394.9811),
    2: (12.589, 16.381, 244.0797),
    3: (13.0, 16.0, 522.9797),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-92.35, 3.6, 1.4875),  # 1
        (-243.37, d2, None),
        (43.92, 7.0, 1.7495),
        (-176.58, 3.9, None),
        (-95.11, 2.2, 1.8052),  # 5
        (42.63, 3.0, None),
        (0.0, 3.0, None),
        (-183.19, 3.5, 1.6398),
        (-222.43, 1.8, None),
        (117.83, 8.0, 1.7755),  # 10
        (-90.56, d11, None),
        (224.68, 3.5, 1.5407),
        (90.28, d13, None),  # 13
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
