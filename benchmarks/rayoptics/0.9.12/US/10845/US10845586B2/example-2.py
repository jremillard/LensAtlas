"""Endoscope objective, 9 elements, 0.97 mm, f/3.6, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.049  # no value depends on it

POSITIONS = {  # d11, d15
    1: (0.27, 1.9),
    2: (1.87, 0.3),
}


def rows(d11, d15):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (0.942, 0.74, None),
        (0.0, 0.35, 1.521),
        (0.0, 0.17, None),
        (-4.022, 1.72, 1.58144),  # 5
        (-1.766, 0.26, None),
        (0.0, 0.7, 1.53172),
        (-1.151, 0.26, 1.92286),
        (-1.825, 0.04, None),
        (0.0, 0.03, None),  # 10
        (0.0, d11, None),
        (0.0, 0.22, 1.7725),
        (1.352, 0.48, 1.69895),
        (4.178, 0.09, None),
        (0.0, d15, None),  # 15
        (4.753, 1.04, 1.816),
        (-4.04, 0.04, None),
        (3.956, 1.44, 1.48749),
        (-2.089, 0.3, 1.95906),
        (15.196, 1.73, None),  # 20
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
