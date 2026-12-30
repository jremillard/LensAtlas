"""Zoom lens, 5 elements, 0.62 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.031  # no value depends on it
DISTANCE = 412.1204  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.8783, 0.71496, -0.73904, 0.54648, -0.28835, 0.10601, -0.026372, 0.0042289, -0.00039459, 1.6282e-05),
    2: (0.0752, 0.43695, -0.24807, 6.0866, -10.806, -25.738, 126.62, -195.21, 132.99, -33.842),
    3: (0.608, -0.35564, 1.5736, -2.4402, -6.3089, 40.733, -95.195, 113.47, -67.782, 16.087),
    4: (-98.9919, -0.47575, 5.5834, -32.705, 106.84, -227.86, 336.24, -332.68, 194.81, -49.953),
    5: (66.9059, -0.51756, 8.1921, -76.597, 422.39, -1539.6, 3834.3, -6302.7, 6123.0, -2643.9),
    6: (11.556, -0.15813, -4.1133, 392.09, -9317.0, 129990.0, -1123600.0, 5975400.0, -18003000.0, 23801000.0),
    7: (-42.0006, -2.0165, 40.507, -1771.6, 53228.0, -1039000.0, 12917000.0, -98612000.0, 421000000.0, -768910000.0),
    8: (-1.6329, -1.7883, 7.7916, 38.408, -1692.7, 20158.0, -133550.0, 517700.0, -1092100.0, 962480.0),
    9: (10.7394, -0.69094, 7.8189, -32.611, 113.01, -670.54, 3724.4, -12121.0, 20478.0, -14190.0),
    10: (0.0, 0.42795, 2.299, -22.487, 271.18, -1710.0, 6686.4, -14846.0, 16782.0, -7276.7),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.5161, 0.24, 1.55),  # 1
    (1.0919, 0.8086, None),
    (1.648, 0.5907, 1.67),
    (97.9056, 0.0929, None),
    (-6.8235, 0.7732, 1.55),  # 5
    (-1.5338, 0.1143, None),
    (2.3218, 0.24, 1.67),
    (1.0503, 0.0616, None),
    (2.2001, 0.4966, 1.54),
    (-0.6938, 0.3125, None),  # 10
    (0.0, 0.2164, 1.52),
    (0.0, 0.6532, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
