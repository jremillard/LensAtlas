"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 253.382  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (4260.221, 40.415, 1.52975),  # 1
    (-361.76, 11.226, None),
    (248.823, 28.852, 1.52975),
    (525.814, 108.214, None),
    (96.813, 32.944, 1.49898),  # 5
    (270.445, 1.123, None),
    (81.77, 25.195, 1.50726),
    (276.381, 3.799, None),
    (336.915, 7.858, 1.59064),
    (49.854, 12.344, None),  # 10
    (60.815, 14.697, 1.49898),
    (56.364, 21.201, None),
    (0.0, 21.201, None),
    (-56.364, 14.697, 1.49898),
    (-60.815, 12.344, None),  # 15
    (-49.854, 7.858, 1.59064),
    (-336.915, 3.799, None),
    (-276.381, 25.195, 1.50726),
    (-81.77, 1.123, None),
    (-270.445, 32.944, 1.49898),  # 20
    (-96.813, 108.214, None),
    (-525.814, 28.852, 1.52975),
    (-248.823, 11.226, None),
    (361.76, 40.415, 1.52975),
    (-4260.221, 253.382, None),  # 25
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
