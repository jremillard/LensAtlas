"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 249.886  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (4147.416, 40.075, 1.52973),  # 1
    (-358.736, 10.935, None),
    (245.004, 28.319, 1.52973),
    (522.59, 107.227, None),
    (96.118, 33.381, 1.49895),  # 5
    (268.605, 1.155, None),
    (80.601, 26.021, 1.50726),
    (279.428, 3.375, None),
    (340.818, 6.916, 1.59065),
    (49.175, 11.468, None),  # 10
    (60.172, 14.287, 1.49895),
    (55.864, 21.248, None),
    (0.0, 21.248, None),
    (-55.864, 14.287, 1.49895),
    (-60.172, 11.468, None),  # 15
    (-49.175, 6.916, 1.59065),
    (-340.818, 3.375, None),
    (-279.428, 26.021, 1.50726),
    (-80.601, 1.155, None),
    (-268.605, 33.381, 1.49895),  # 20
    (-96.118, 107.227, None),
    (-522.59, 28.319, 1.52973),
    (-245.004, 10.935, None),
    (358.736, 40.075, 1.52973),
    (-4147.416, 249.887, None),  # 25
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
