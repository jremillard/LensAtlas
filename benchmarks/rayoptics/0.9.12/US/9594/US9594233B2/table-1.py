"""Zoom lens, 5 elements, 21.92 to 24.064 mm, f/2.413 to 2.526. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10
    1: (38.793, 21.71144),
    2: (33.214, 22.9179),
}


def rows(d2, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (1168.0, 1.73, 1.516),  # 1
        (24.9, d2, None),
        (50.1, 5.99, 1.603),
        (-50.1, 0.92, None),
        (17.7, 10.18, 1.667),  # 5
        (92.5, 1.13, None),
        (-40.9, 2.95, 1.785),
        (14.6, 1.14, None),
        (99.2, 5.7, 1.639),
        (-17.7, d10, None),  # 10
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
