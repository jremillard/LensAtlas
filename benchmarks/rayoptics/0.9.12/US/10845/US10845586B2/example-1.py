"""Endoscope objective, 9 elements, 1.02 mm, f/3.57, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.051  # no value depends on it

POSITIONS = {  # d8, d11
    1: (0.45, 0.97),
    2: (1.24, 0.18),
}


def rows(d8, d11):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.53, 1.883),  # 1
        (1.8, 1.65, None),
        (0.0, 0.61, 1.521),
        (0.0, 1.15, None),
        (-8.042, 0.45, 1.883),  # 5
        (2.669, 2.27, 1.84666),
        (0.0, 0.05, None),
        (0.0, d8, None),
        (2.185, 0.8, 1.48749),
        (2.272, 0.83, None),  # 10
        (0.0, d11, None),
        (0.0, 0.08, None),
        (4.335, 1.18, 1.6727),
        (-1.766, 0.45, 2.0033),
        (-8.149, 0.05, None),  # 15
        (-72.358, 0.83, 1.69895),
        (-3.415, 0.05, None),
        (8.082, 1.01, 1.48749),
        (-3.427, 0.45, 1.95906),
        (-11.59, 4.96, None),  # 20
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
