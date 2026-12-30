"""Zoom lens, 20 elements, 4.15 to 8.3 mm, f/2.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

POSITIONS = {  # d10, d16, d25, d27, d33
    1: (24.8, 1.0, 1.77, 3.2, 2.224562),
    2: (3.37, 3.55, 20.66, 3.2, 2.203639),
}


def rows(d10, d16, d25, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (38.689, 4.29, 1.72151),  # 1
        (255.382, 0.2, None),
        (21.848, 0.7, 1.883),
        (8.918, 3.63, None),
        (-305.287, 1.2, 1.7859),  # 5
        (12.598, 43.0, None),
        (0.0, 6.2, None),
        (-55.286, 1.91, 1.834),
        (-19.101, 0.9, 1.48749),
        (72.501, d10, None),  # 10
        (-16.092, 1.53, 1.51742),
        (-18.204, 0.2, None),
        (-1132.196, 2.17, 1.51633),
        (-67.789, 0.1, None),
        (58.916, 2.71, 1.60311),  # 15
        (-272.267, d16, None),
        (25.146, 6.14, 1.497),
        (-59.634, 1.8, 1.52249),
        (45.773, 0.18, None),
        (21.957, 4.09, 1.497),  # 20
        (-249.783, 3.19, None),
        (46.875, 1.0, 1.834),
        (10.913, 5.69, 1.48749),
        (-15.645, 0.9, 1.834),
        (-151.415, d25, None),  # 25
        (276.664, 1.48, 1.48749),
        (-67.128, d27, None),
        (0.0, 0.81, 1.55),
        (0.0, 1.6, 1.52),
        (0.0, 0.57, 1.55),  # 30
        (0.0, 20.0, 1.58913),
        (0.0, 0.8, 1.51633),
        (0.0, d33, None),  # 33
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
