"""Lithography lens for 248 nm, NA 0.48, example 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 26  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1332.715, 19.816, 1.50838),  # 1
    (-565.036, 0.125, None),
    (1213.556, 12.5, 1.50838),
    (178.094, 17.614, None),
    (1737.407, 12.5, 1.50838),  # 5
    (217.577, 68.375, None),
    (398.868, 27.7, 1.50838),
    (-414.411, 0.125, None),
    (273.365, 24.06, 1.50838),
    (-694.657, 0.125, None),  # 10
    (214.7, 32.882, 1.50838),
    (-521.898, 1.06, None),
    (3636.652, 12.5, 1.50838),
    (85.823, 31.825, None),
    (-124.767, 12.5, 1.50838),  # 15
    (151.401, 19.805, None),
    (1233.963, 13.092, 1.50838),
    (-631.567, 15.843, None),
    (703.428, 17.03, 1.50838),
    (-402.53, 0.125, None),  # 20
    (442.276, 29.028, 1.50838),
    (-180.319, 52.693, None),
    (362.711, 12.5, 1.50838),
    (118.168, 25.749, None),
    (-100.287, 39.227, 1.50838),  # 25
    (1003.801, 37.669, None),
    (-1240.566, 40.379, 1.50838),
    (-203.209, 0.404, None),
    (1276.499, 30.364, 1.50838),
    (-257.384, 0.125, None),  # 30
    (321.056, 29.361, 1.50838),
    (-691.355, 0.125, None),
    (172.662, 30.058, 1.50838),
    (466.284, 0.125, None),
    (119.054, 55.556, 1.50838),  # 35
    (70.157, 26.68, None),
    (-1400.393, 12.5, 1.50838),
    (1663.52, 0.125, None),
    (60.955, 14.621, 1.50838),
    (62.656, 11.601, None),  # 40
    (137.312, 28.753, 1.50838),
    (131.425, 0.125, None),
    (68.465, 18.479, 1.50838),
    (434.028, 2.997, None),
    (-244.457, 10.0, 1.50838),  # 45
    (-4672.849, 14.812, None),  # 46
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
