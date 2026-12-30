"""Zoom lens for a copying machine, 6 elements, 210 to 185 mm, f/6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d11, d13
    1: (0.49, 1.8, 6.7, 2.38, 392.6945),
    2: (17.43, 2.0, 6.5, 13.08, 246.2014),
    3: (15.5, 2.0, 6.5, 15.0, 520.2213),
}


def rows(d2, d4, d8, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-137.72, 3.79, 1.5168),  # 1
        (-650.0, d2, None),
        (54.9, 6.5, 1.713),
        (139.34, d4, None),
        (92.39, 5.0, 1.6204),  # 5
        (147.91, 3.5, None),
        (-213.28, 4.25, 1.5927),
        (45.21, d8, None),
        (0.0, 0.0, None),
        (83.42, 6.5, 1.7725),  # 10
        (-137.68, d11, None),
        (168.53, 3.59, 1.5182),
        (83.99, d13, None),  # 13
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
