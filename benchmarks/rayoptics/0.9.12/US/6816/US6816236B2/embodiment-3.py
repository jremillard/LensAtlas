"""Lithography lens for 1:1 copies, 405 nm, f 1500, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 192.384  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (354.641, 22.81, 1.52975),  # 1
    (-253.815, 9.199, None),
    (215.696, 14.682, 1.52975),
    (693.662, 46.926, None),
    (-1496.025, 21.334, 1.49898),  # 5
    (480.589, 12.982, None),
    (51.578, 14.332, 1.49898),
    (160.571, 2.99, None),
    (44.86, 15.34, 1.50726),
    (149.013, 1.066, None),  # 10
    (238.468, 3.965, 1.63776),
    (28.481, 26.197, None),
    (0.0, 26.197, None),
    (-28.481, 3.965, 1.63776),
    (-238.468, 1.066, None),  # 15
    (-149.013, 15.34, 1.50726),
    (-44.86, 2.99, None),
    (-160.571, 14.332, 1.49898),
    (-51.578, 12.982, None),
    (-480.589, 21.334, 1.49898),  # 20
    (1496.025, 46.926, None),
    (-693.662, 14.682, 1.52975),
    (-215.696, 9.199, None),
    (253.815, 22.81, 1.52975),
    (-354.641, 192.384, None),  # 25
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
