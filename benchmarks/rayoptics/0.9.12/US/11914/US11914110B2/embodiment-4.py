"""Miniature camera lens, 6 elements, 5.58 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0061, 0.00028455, -0.0018415, 0.0070305, -0.011812, 0.01127, -0.0064869, 0.002206, -0.00040991, 3.1586e-05),
    2: (-0.0102, -0.038962, 0.031139, -0.012208, -0.0039811, 0.0087146, -0.0058702, 0.0021461, -0.00042362, 3.5426e-05),
    3: (0.1557, -0.063514, 0.051538, -0.0035825, -0.036181, 0.047611, -0.033413, 0.014103, -0.0033307, 0.0003394),
    4: (0.0814, -0.031107, 0.030066, 0.018587, -0.06687, 0.093919, -0.081854, 0.045446, -0.014526, 0.0020412),
    5: (-33.71, -0.036172, 0.0021062, 0.013706, -0.089816, 0.17057, -0.17837, 0.10639, -0.034057, 0.0045319),
    6: (-99.0, -0.075125, 0.031859, -0.029536, 0.011341, -0.0037043, 0.00097024, 0.00031955, -0.00028116, 4.7835e-05),
    7: (-0.2684, -0.11104, 0.067344, -0.09579, 0.12969, -0.12133, 0.070317, -0.023722, 0.0042774, -0.00032002),
    8: (-9.8307, -0.082078, 0.031259, -0.02579, 0.025249, -0.017216, 0.0073954, -0.0019019, 0.00026867, -1.6046e-05),
    9: (99.0, -0.015898, -0.0049669, -0.003424, 0.0032894, -0.0012374, 0.00030617, -6.8124e-05, 1.1216e-05, -7.8322e-07),
    10: (-1.0101, 0.04305, -0.022919, 0.0050019, -0.00059588, 0.00018852, -3.7969e-05, 6.5508e-07, 4.7688e-07, -3.3748e-08),
    11: (-0.0008, -0.015253, -0.015956, 0.008511, -0.0015257, 0.00011588, -1.0394e-07, -6.0884e-07, 4.0038e-08, -8.6204e-10),
    12: (-0.991, -0.068582, 0.017882, -0.0040525, 0.00072327, -9.7784e-05, 9.4565e-06, -6.0929e-07, 2.31605e-08, -3.8677e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.2394, 1.0221, 1.55),  # 1
    (10.4465, 0.1113, None),
    (7.0434, 0.3266, 1.67),
    (3.6193, 0.4811, None),
    (27.8492, 0.536, 1.54),  # 5
    (62.2704, 0.1979, None),
    (20.9546, 0.4046, 1.67),
    (22.2142, 0.4785, None),
    (412.8754, 0.8075, 1.55),
    (-2.0583, 0.5332, None),  # 10
    (-3.629, 0.5372, 1.54),
    (2.9069, 0.2582, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7959, None),  # 14
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
