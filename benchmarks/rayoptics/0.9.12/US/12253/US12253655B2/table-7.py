"""Miniature camera lens, 5 elements, 7.48 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.702, 0.02781, -0.00126, 0.04796, -0.1119, 0.1395, -0.1031, 0.04497, -0.01068, 0.00105),
    2: (-84.12, -0.1168, 0.08764, 0.3123, -0.8534, 0.9842, -0.6416, 0.2456, -0.05171, 0.00465),
    3: (-99.0, -0.2469, 0.5368, -0.3684, -0.2338, 0.6724, -0.5872, 0.2685, -0.06485, 0.00657),
    4: (36.6, -0.02261, 0.2823, -0.3144, 0.1658, -0.07549, 0.1716, -0.2154, 0.1137, -0.02192),
    5: (-90.85, 0.1717, -0.05063, -0.4839, 1.888, -4.1, 5.311, -4.038, 1.656, -0.2822),
    6: (37.57, 0.2226, 0.07084, -1.097, 3.82, -8.027, 10.36, -7.982, 3.364, -0.5961),
    7: (1.01, 0.02791, -0.01437, -0.1549, 0.392, -0.4793, 0.3291, -0.1271, 0.02573, -0.00213),
    8: (-2.561, 0.08999, -0.1908, 0.1572, -0.06744, 0.01408, -0.00855, 0.00812, -0.00288, 0.00033),
    9: (-1.339, 0.2359, -0.4815, 0.4882, -0.2548, 0.04089, 0.02696, -0.01689, 0.00375, -0.00031),
    10: (0.4264, 0.09684, -0.1981, 0.1425, -0.01206, -0.05044, 0.03765, -0.01273, 0.00216, -0.00015),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.793, 0.867, 1.54),  # 1
    (4.205, 0.1, None),
    (1270.618, 0.305, 1.66),
    (-32.6, 1.553, None),
    (-7.213, 0.301, 1.54),  # 5
    (7.208, 1.255, None),
    (-4.696, 0.49, 1.66),
    (-3.307, 0.344, None),
    (-1.941, 0.364, 1.54),
    (-3.558, 0.365, None),  # 10
    (0.0, 0.11, None),
    (0.0, 0.345, None),  # 12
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
