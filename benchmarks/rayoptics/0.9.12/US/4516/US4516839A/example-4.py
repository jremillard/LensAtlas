"""Zoom lens, 15 elements, 28.7 to 83 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d18, d24
    1: (57.136, 3.0, 9.5, 37.676515),
    2: (20.802, 6.221, 6.56, 48.774785),
    3: (1.0, 11.479, 1.5, 62.671533),
}


def rows(d7, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (1113.671, 4.0, 1.5168),  # 1
        (-256.95, 0.15, None),
        (254.511, 2.5, 1.8075),
        (31.529, 9.2, None),
        (-402.311, 2.1, 1.5168),  # 5
        (34.81, 6.0, 1.80518),
        (105.93, d7, None),
        (86.466, 1.5, 1.75),
        (33.407, 6.5, 1.7725),
        (-41.419, 1.5, 1.80518),  # 10
        (-76.708, 0.15, None),
        (26.69, 4.0, 1.67),
        (74.115, d13, None),
        (408.916, 3.0, 1.80518),
        (-43.388, 1.2, 1.6968),  # 15
        (46.721, 1.797, None),
        (-70.031, 1.3, 1.60311),
        (95.768, d18, None),
        (189.882, 1.2, 1.8075),
        (17.866, 4.3, 1.60311),  # 20
        (-38.98, 0.14, None),
        (249.057, 6.0, 1.67),
        (-16.731, 1.5, 1.7425),
        (-294.053, d24, None),  # 24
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
