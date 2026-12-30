"""Miniature camera lens, 8 elements, 5.45 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28
    1: (0.0, 0.00068731756, -0.00016938832, 1.9366416e-05, -1.2196524e-06, 4.7016183e-08, -1.1309393e-09, 1.5844855e-11, -9.9055051e-14, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.00087931041, -0.00029131138, 2.7638015e-05, -8.8307653e-07, -1.0710732e-08, 8.0298668e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.00021202455, -5.1351906e-05, -2.5573473e-06, 1.8428041e-06, -2.172838e-07, 7.7816422e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.0003149002, -9.1084131e-05, 3.2092109e-05, -5.3444623e-06, 4.6830155e-07, -1.3860065e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.011019132, -0.0005964292, -8.9845444e-06, 7.9219466e-05, 1.9334229e-05, -4.894287e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -0.013740838, -0.00042278809, -0.00075524714, 0.00042225864, 3.0690476e-05, -2.583547e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -0.038596286, 0.035437709, -0.043132662, 0.03335191, -0.016169166, 0.0044622721, -0.00053711772, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (2.57804, -0.073683649, 0.081810547, -0.088024178, 0.05999948, -0.02521592, 0.0059096628, -0.00059246464, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-23.6639, -0.0044459008, 0.032004569, -0.039582243, 0.026124527, -0.010037691, 0.0020967352, -0.00018430542, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, -0.0099071891, -0.00043018582, 0.0006518313, -0.00048164244, 0.00020153484, -4.2291435e-05, 3.4231679e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.017725824, 0.0091940854, -0.0085235813, 0.0045056725, -0.0016160005, 0.00037249035, -5.2322498e-05, 4.0818669e-06, -1.3514072e-07, 0.0, 0.0, 0.0, 0.0),
    13: (18.0403, -0.028691568, 0.0080861006, -0.0037983299, 0.0015541855, -0.00049196246, 0.00010150972, -1.2385736e-05, 8.1802595e-07, -2.2693819e-08, 0.0, 0.0, 0.0, 0.0),
    14: (-0.199052, -0.0074907519, -0.011053103, 0.0052336243, -0.0018260823, 0.00050522101, -0.00010809164, 1.6661544e-05, -1.7290821e-06, 1.1261972e-07, -4.1148456e-09, 6.3861283e-11, 0.0, 0.0),
    15: (-1.10027, 0.021695616, -0.016544237, 0.0051034416, -0.001042434, 0.00014902914, -1.5091084e-05, 1.0789415e-06, -5.3521447e-08, 1.7676229e-09, -3.5343963e-11, 3.2728908e-13, 0.0, 0.0),
    16: (-12.803, -0.02766601, -0.0034160475, 0.0045846148, -0.0017024347, 0.00037947161, -5.620561e-05, 5.7052231e-06, -3.9882107e-07, 1.888835e-08, -5.7921985e-10, 1.0383093e-11, -8.2652273e-14, 0.0),
    17: (-0.840902, -0.075916846, 0.017373479, -0.0035154895, 0.0005754536, -7.5487977e-05, 7.6693234e-06, -5.7704904e-07, 3.0160373e-08, -9.5694509e-10, 9.9982213e-12, 4.4951096e-13, -1.7914153e-14, 2.0043841e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-45.4545, 0.864, 1.547),  # 1
    (6.8902, 2.319, None),
    (5.4364, 2.533, 1.734),
    (-47.0666, 0.37, None),
    (5.038, 0.501, 1.544),  # 5
    (5.5973, 0.292, None),
    (0.0, 0.155, None),
    (88.4851, 0.243, 1.639),
    (3.9646, 0.052, None),
    (4.2514, 1.331, 1.544),  # 10
    (-5.5707, 1.46, None),
    (25.7812, 0.547, 1.614),
    (13.3962, 0.134, None),
    (3.2621, 0.624, 1.544),
    (4.141, 0.938, None),  # 15
    (3.5912, 0.544, 1.587),
    (2.111, 0.45, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.426, None),  # 19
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
print(json.dumps(out))
