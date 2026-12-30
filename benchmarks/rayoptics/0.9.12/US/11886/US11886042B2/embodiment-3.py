"""Miniature camera lens, 8 elements, 9 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.19177, -0.00031721, 0.00069603, -8.7601e-05, -3.9501e-05, 1.348e-05, -1.2141e-06, 0.0, 0.0, 0.0),
    3: (2.8295, -0.16873, 0.20431, -0.14671, 0.070121, -0.023184, 0.0052619, -0.00077892, 6.7188e-05, -2.5449e-06),
    4: (-9.7522, -0.16475, 0.19241, -0.11837, 0.046418, -0.012756, 0.0026669, -0.00041818, 4.1987e-05, -1.9105e-06),
    5: (-8.3669, -0.0625, 0.055703, -0.014513, -0.0035853, 0.0021605, 0.00036308, -0.00037498, 7.7097e-05, -5.2333e-06),
    6: (9.5818, 0.027467, -0.036499, 0.041454, -0.028326, 0.011834, -0.0028995, 0.00038618, -2.2727e-05, 1.9992e-07),
    7: (-15.637, 0.099708, -0.16082, 0.15093, -0.08985, 0.035577, -0.0093089, 0.0015348, -0.00014406, 5.8693e-06),
    8: (-7.2657, 0.052404, -0.15946, 0.17031, -0.10604, 0.043039, -0.011627, 0.0020162, -0.00020248, 8.9488e-06),
    9: (-4.8077, -0.01469, -0.033385, 0.044792, -0.024511, 0.0071543, -0.0011232, 7.6149e-05, 0.0, 0.0),
    10: (-19.989, -0.024958, -0.010641, 0.0089602, -0.0032595, 0.00035134, 0.0, 0.0, 0.0, 0.0),
    11: (-9.9885, -0.020077, -0.0089378, 0.0070451, -0.0025819, 0.00038202, -1.0209e-05, 0.0, 0.0, 0.0),
    12: (-2.0848, 0.023567, -0.02894, 0.01511, -0.0047812, 0.00017935, 0.00034311, -9.8437e-05, 8.8133e-06, 0.0),
    13: (-5.141, -0.0089401, -0.0034938, -0.0010485, 0.0037469, -0.0026672, 0.00085935, -0.0001347, 8.3627e-06, 0.0),
    14: (-8.4212, -0.09099, 0.024654, -0.0098069, 0.0052052, -0.0023271, 0.00062425, -8.7112e-05, 4.8832e-06, 0.0),
    15: (-9.8709, -0.061664, 0.017292, -0.0049373, 0.0010895, -0.0001429, 9.2787e-06, -1.475e-07, -8.0415e-09, 0.0),
    16: (7.386, -0.031672, 0.011685, -0.0040352, 0.00091968, -0.00011146, 5.3289e-06, 1.7161e-07, -2.7583e-08, 7.9272e-10),
    17: (8.1143, -0.036528, 0.011206, -0.003326, 0.00071275, -0.00010379, 1.0134e-05, -6.4126e-07, 2.3573e-08, -3.746e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.039, None),  # 1
    (3.101, 1.226, 1.5444),
    (5.199, 0.087, None),
    (2.548, 0.3, 1.68),
    (2.716, 0.283, None),  # 5
    (9.131, 1.008, 1.5444),
    (-43.502, 0.104, None),
    (8.863, 0.35, 1.68),
    (4.439, 0.636, None),
    (10.879, 0.416, 1.68),  # 10
    (10.165, 0.775, None),
    (-4.541, 0.5, 1.68),
    (-3.852, 0.05, None),
    (8.841, 0.5, 1.5444),
    (4.952, 1.023, None),  # 15
    (-16.15, 0.596, 1.5444),
    (18.433, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.677, None),  # 19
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
