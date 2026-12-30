"""Miniature camera lens, 8 elements, 4.54 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0385, 0.0012955, -0.0040303, 0.0050713, -0.0015162, -0.0029843, 0.0037938, -0.0019269, 0.00046549, -4.5487e-05),
    2: (-94.2624, -0.027204, 0.05921, -0.073851, 0.061954, -0.034337, 0.011336, -0.001782, 8.2376e-06, 2.1874e-05),
    3: (-3.3992, -0.1063, 0.033132, 0.14412, -0.44025, 0.66736, -0.60158, 0.32552, -0.096928, 0.012119),
    4: (-1.7094, -0.077572, -0.061847, 0.59983, -2.094, 4.5736, -6.3531, 5.4566, -2.6343, 0.54903),
    6: (5.9445, 0.0075542, -0.31809, 1.4814, -4.6569, 9.3142, -11.927, 9.4805, -4.258, 0.82727),
    7: (24.4211, 0.063017, -0.72623, 2.4088, -5.3047, 7.9219, -7.9111, 5.0735, -1.8914, 0.31205),
    8: (-99.0081, 0.19192, -1.3488, 3.7286, -6.8547, 8.385, -6.6532, 3.2628, -0.88779, 0.10139),
    9: (-99.0267, 0.30504, -1.4336, 3.3847, -5.2849, 5.4494, -3.6912, 1.5876, -0.39432, 0.043658),
    10: (51.7806, 0.22399, -0.90582, 1.9519, -2.5588, 2.1371, -1.1513, 0.39048, -0.076193, 0.0065418),
    11: (-47.3207, 0.0014899, -0.16062, 0.23594, -0.11465, -0.029012, 0.065053, -0.034189, 0.0083831, -0.00083023),
    12: (95.4126, 0.044031, -0.091718, 0.061222, -0.0032334, -0.056587, 0.063047, -0.031607, 0.0077277, -0.00073889),
    13: (-9.134, 0.074221, -0.21427, 0.3077, -0.29345, 0.17322, -0.061514, 0.012776, -0.0014242, 6.533e-05),
    14: (2.2799, 0.22395, -0.4708, 0.51804, -0.41026, 0.21193, -0.06699, 0.01248, -0.0012583, 5.289e-05),
    15: (3.1865, 0.27276, -0.35611, 0.26034, -0.13585, 0.050567, -0.012743, 0.0020289, -0.00018238, 7.0252e-06),
    16: (1.7031, 0.011468, -0.081706, 0.081395, -0.039003, 0.010916, -0.001867, 0.00019206, -1.0895e-05, 2.6081e-07),
    17: (-15.2351, -0.07248, 0.021938, -0.0036893, 0.00080384, -0.00031144, 7.714e-05, -1.0152e-05, 6.8082e-07, -1.8538e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1586, 0.86, 1.55),  # 1
    (14.593, 0.1, None),
    (2.5439, 0.1904, 1.67),
    (1.8107, 0.2412, None),
    (0.0, 0.1705, None),  # 5
    (-43.1767, 0.3651, 1.55),
    (-5.9661, 0.102, None),
    (175.0677, 0.1978, 1.67),
    (-113.7987, 0.1009, None),
    (-34.2864, 0.2659, 1.55),  # 10
    (-27.3634, 0.4977, None),
    (-16.0453, 0.4418, 1.67),
    (-2.0888, 0.0977, None),
    (-4.7409, 0.3501, 1.55),
    (-5.6889, 0.1667, None),  # 15
    (-5.6307, 0.4, 1.67),
    (2.2619, 0.95, None),  # 17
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
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[15]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
