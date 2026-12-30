"""Zoom lens, 9 elements, 8.2641 to 23.213 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 1.049, 13.466, 1.197565),
    2: (7.614, 1.814, 5.687, 1.197688),
    3: (13.283, 1.0, 0.832, 1.197872),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (24.7617, 1.2, 1.84666),  # 1
        (17.1917, 0.5, None),
        (17.9233, 8.0, 1.7725),
        (292.8233, d4, None),
        (50.4082, 0.9, 1.6968),  # 5
        (8.4202, 3.4, None),
        (-16.725, 0.9, 1.6968),
        (35.7904, d8, None),
        (21.857, 2.0, 1.84666),
        (-326.2179, d10, None),  # 10
        (0.0, 1.5, None),
        (9.3737, 2.5, 1.7495),
        (-14.4963, 1.1838, None),
        (-7.3176, 1.0, 1.84666),
        (10.8802, 1.8442, None),  # 15
        (-14.1044, 2.3, 1.60311),
        (-7.2266, 0.15, None),
        (23.7943, 3.8, 1.60311),
        (-12.2012, 2.0, None),
        (0.0, 8.6, 1.51633),  # 20
        (0.0, 1.0, 1.51633),
        (0.0, 4.0, 1.54771),
        (0.0, 0.8, None),
        (0.0, 1.7, 1.51633),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
