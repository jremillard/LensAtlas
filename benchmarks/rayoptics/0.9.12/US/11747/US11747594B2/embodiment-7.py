"""Miniature camera lens, 7 elements, 7.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.0404, -0.00087604, -0.0019, 6.416e-05, -1.1324e-05, -0.00098222),
    3: (-30.0, -0.0080133, 0.0018929, 0.001414, -3.1357e-05, -0.00026385),
    4: (25.0, 0.01547, 0.0084085, 0.0063782, 0.0037662, -0.0014588),
    5: (6.1167, 0.0035642, 0.012206, 0.0093122, 0.0052251, 0.0086819),
    6: (-21.4892, -0.033078, -0.004557, 0.012006, 0.0049977, -0.0064339),
    7: (-30.0, 0.022222, 0.018308, 0.0017022, -0.0073911, -0.020316),
    8: (-14.347, 0.081376, 0.0096114, 0.001948, -0.0040087, -0.0054033),
    9: (-30.0, -0.031814, -0.012474, -0.00641, 0.002153, 0.0073537),
    10: (25.0, -0.11615, -0.024073, -0.015757, -0.0051996, -0.0090416),
    11: (-30.0, -0.0058935, -0.002559, 0.0007472, 0.0005246, -3.1808e-06),
    12: (-16.6693, 0.025192, -0.004471, -0.000214, 0.00015361, -2.6984e-05),
    13: (-1.6695, 0.039161, -0.009192, 0.0009866, -1.3976e-05, -1.1882e-05),
    14: (-4.8092, 0.0055931, -0.001679, 0.0004355, -2.8666e-05, -1.1076e-06),
    15: (1.6625, 0.0086814, -0.003038, 0.0003408, 1.7498e-06, -8.3533e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6392, None),  # 1
    (1.6461, 0.9121, 1.55),
    (919.8064, 0.0735, None),
    (36.4582, 0.23, 1.67),
    (2.9484, 0.3588, None),  # 5
    (5.8982, 0.2545, 1.64),
    (-24.5543, 0.1372, None),
    (-4.0634, 0.2, 1.55),
    (16.8038, 0.3587, None),
    (-22.7172, 0.2, 1.55),  # 10
    (57.6118, 0.9724, None),
    (-6.1741, 0.3629, 1.64),
    (-4.3209, 0.811, None),
    (-1.9712, 0.509, 1.54),
    (-4.586, 0.4399, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.5, None),  # 17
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
