"""Miniature camera lens, 6 elements, 3.05 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.0342, 0.048404, 4.1826, -85.487, 1117.7, -9878.8, 61114.0, -270410.0, 865110.0, -2002900.0),
    2: (8.4426, -0.024936, -0.38792, 7.9726, -116.15, 1035.8, -5764.1, 18988.0, -26380.0, -54495.0),
    3: (-96.0611, -0.157, 1.5646, -25.326, 245.21, -1562.4, 6686.9, -19339.0, 37264.0, -45824.0),
    4: (0.0, 0.18795, -2.3564, -32.224, 734.52, -7156.1, 43131.0, -174790.0, 489990.0, -953470.0),
    5: (0.0, 0.41179, -4.1497, 1.3602, 165.93, -1251.2, 3398.2, 6992.1, -90848.0, 355610.0),
    6: (-89.7515, 0.50177, -4.7714, 30.266, -155.11, 588.71, -1614.3, 3162.3, -4374.0, 4167.6),
    7: (-13.2154, 0.028405, -2.9578, 15.795, -49.871, 83.966, -8.0753, -299.7, 709.22, -840.94),
    8: (0.0, -0.17075, -1.0033, 2.154, 12.071, -98.651, 349.45, -776.64, 1179.7, -1258.5),
    9: (0.0, 0.046601, -0.72915, 1.3176, -0.43462, -2.3778, 5.1, -4.9945, 2.5668, -0.50583),
    10: (-1.0, 0.26662, -0.40582, -0.25744, 2.9768, -7.4973, 10.459, -8.4313, 2.9737, 1.1978),
    11: (-63.7171, -0.21179, 0.039163, 0.34886, -0.64676, 0.59379, -0.32684, 0.10721, -0.015837, -0.0023856),
    12: (-4.305, -0.25093, 0.34471, -0.37499, 0.31356, -0.19964, 0.095507, -0.034083, 0.009033, -0.0017654),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3552, 0.4009, 1.55),  # 1
    (2.8463, 0.29, None),
    (-49.0514, 0.3544, 1.55),
    (-4.1419, 0.04, None),
    (-7.5934, 0.215, 1.68),  # 5
    (-13.2928, 0.1214, None),
    (-33.2716, 0.215, 1.67),
    (5.5893, 0.189, None),
    (-3.0061, 0.7206, 1.55),
    (-0.7876, 0.1825, None),  # 10
    (3.1914, 0.42, 1.54),
    (0.7334, 0.6751, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3162, None),  # 14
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
