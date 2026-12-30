"""Telephoto lens, 8 elements, 291 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (11.49, 73.59, 54.954781),
    2: (12.51, 72.57, 54.954903),
    3: (25.3, 59.78, 54.943554),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (163.788, 8.21, 1.48749),  # 1
        (-1820.141, 0.5, None),
        (74.742, 12.0, 1.43875),
        (3555.257, 2.65, None),
        (0.0, 3.5, 1.8044),  # 5
        (220.063, 42.42, None),
        (56.85, 2.5, 1.744),
        (32.121, 10.0, 1.497),
        (505.628, d9, None),
        (-427.554, 6.0, 1.80518),  # 10
        (-72.989, 2.2, 1.57135),
        (36.096, d12, None),
        (-78.673, 5.21, 1.60562),
        (-54.918, d14, None),  # 14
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
