"""Miniature camera lens, 6 elements, 3.95 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.024, -0.0062018, 0.031471, -0.15064, 0.44709, -0.82602, 0.95158, -0.6671, 0.26011, -0.043453),
    2: (-26.6376, -0.029334, 0.064432, -0.17114, 0.51874, -1.1276, 1.5356, -1.2652, 0.57491, -0.11081),
    4: (-1.4654, -0.11437, 0.22287, 0.22559, -2.4271, 7.9746, -15.28, 17.534, -11.085, 2.9603),
    5: (-0.2892, -0.093994, 0.30128, -0.35998, 0.78865, -2.3724, 5.1571, -6.6205, 4.6506, -1.367),
    6: (-44.1015, -0.12251, 0.58183, -4.2678, 19.749, -57.543, 104.89, -115.92, 70.871, -18.322),
    7: (-44.5126, -0.077339, -0.26028, 1.9124, -7.3594, 16.574, -22.989, 19.319, -9.0487, 1.8188),
    8: (71.0486, -0.15343, -0.043882, 0.44579, -1.1486, 1.6051, -1.4369, 0.8718, -0.37411, 0.0804),
    9: (-81.9119, -0.13571, -0.069713, 0.28767, -0.4075, 0.2427, 0.037525, -0.12086, 0.055242, -0.0083144),
    10: (-99.0, -0.0094242, -0.05548, -0.14816, 0.43966, -0.57599, 0.43091, -0.18753, 0.044092, -0.0043174),
    11: (-4.7161, 0.098297, -0.24382, 0.21446, -0.11198, 0.045067, -0.014592, 0.0032933, -0.00042858, 2.3646e-05),
    12: (-3.734, -0.028738, -0.22152, 0.25401, -0.12494, 0.035091, -0.006051, 0.00063678, -3.7689e-05, 9.6466e-07),
    13: (-10.1271, -0.13438, 0.069307, -0.026737, 0.0068597, -0.0010231, 3.0431e-05, 1.6302e-05, -2.4643e-06, 1.1007e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5439, 0.7487, 1.55),  # 1
    (6.402, 0.1597, None),
    (0.0, 0.0087, None),
    (7.4371, 0.2, 1.67),
    (3.0602, 0.208, None),  # 5
    (6.9408, 0.3859, 1.55),
    (14.9115, 0.2049, None),
    (21.0264, 0.3, 1.67),
    (18.7645, 0.2864, None),
    (-1476.2918, 0.655, 1.55),  # 10
    (-1.2629, 0.2127, None),
    (-2.8586, 0.325, 1.54),
    (1.5748, 0.5504, None),
    (0.0, 0.1101, 1.52),
    (0.0, 0.3345, None),  # 15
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
