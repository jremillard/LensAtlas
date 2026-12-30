"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 266.899  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-1920.323, 39.661, 1.52975),  # 1
    (-397.408, 9.167, None),
    (340.717, 31.982, 1.52975),
    (-6343.752, 54.201, None),
    (941.954, 36.208, 1.49898),  # 5
    (-2082.215, 2.866, None),
    (103.072, 35.941, 1.49898),
    (239.242, 0.496, None),
    (97.608, 33.813, 1.50726),
    (176.588, 9.681, None),  # 10
    (228.465, 5.949, 1.65072),
    (53.432, 40.818, None),
    (0.0, 40.818, None),
    (-53.432, 5.949, 1.65072),
    (-228.465, 9.681, None),  # 15
    (-176.588, 33.813, 1.50726),
    (-97.608, 0.496, None),
    (-239.242, 35.941, 1.49898),
    (-103.072, 2.866, None),
    (2082.215, 36.208, 1.49898),  # 20
    (-941.954, 54.201, None),
    (6343.752, 31.982, 1.52975),
    (-340.717, 9.167, None),
    (397.408, 39.661, 1.52975),
    (1920.323, 266.898, None),  # 25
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
