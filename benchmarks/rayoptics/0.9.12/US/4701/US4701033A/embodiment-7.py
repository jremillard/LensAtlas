"""Zoom lens, 9 elements, 39 to 62 mm, f/3.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d14, d16
    1: (2.0, 6.127, 13.171, 11.831065),
    2: (17.929, 1.627, 3.028, 26.474933),
}


def rows(d5, d8, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (72.723, 1.5, 1.84666),  # 1
        (36.11, 3.3, 1.7545),
        (99.738, 0.15, None),
        (20.577, 3.2, 1.6968),
        (33.202, d5, None),  # 5
        (-72.949, 1.1, 1.6968),
        (26.059, 1.7, 1.84666),
        (90.879, d8, None),
        (27.153, 2.2, 1.7725),
        (-29.043, 0.55, None),  # 10
        (-16.039, 0.8, 1.75),
        (28.462, 2.373, None),
        (94.968, 3.78, 1.8075),
        (-18.147, d14, None),
        (-28.33, 1.8, 1.7725),  # 15
        (-1952.438, d16, None),  # 16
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
