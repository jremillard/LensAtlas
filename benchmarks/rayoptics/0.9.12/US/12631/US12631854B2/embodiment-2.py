"""Miniature camera lens, 7 elements, 5.253 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0441, 0.016594, 0.005329, -0.0071074, 0.014151, -0.016505, 0.011528, -0.0047196, 0.0010561, -0.00010292),
    2: (-56.971, 0.025731, -0.042631, 0.090435, -0.14674, 0.15157, -0.096955, 0.0372, -0.0078366, 0.00069414),
    3: (-212.01, 0.00070741, 0.0011928, 0.017959, -0.019628, 0.0099703, 0.00017315, -0.0023319, 0.00093779, -0.0001154),
    4: (12.738, 0.0069242, -0.0080797, 0.045716, -0.058324, 0.05606, -0.044887, 0.028668, -0.011296, 0.0019611),
    5: (-318.96, -0.046523, 0.024857, -0.12823, 0.31424, -0.4556, 0.40155, -0.21203, 0.061873, -0.0076716),
    6: (-657.92, -0.042246, 0.016879, -0.062869, 0.11523, -0.12237, 0.075975, -0.026027, 0.004272, -0.00020217),
    7: (911.74, -0.053315, 0.056325, -0.15933, 0.2553, -0.24512, 0.1423, -0.047966, 0.0085902, -0.00063182),
    8: (-911.92, -0.063456, 0.053623, -0.11487, 0.14323, -0.10604, 0.047291, -0.01226, 0.0016946, -9.6626e-05),
    9: (-4.395, -0.043233, 0.024167, -0.011386, -0.0020943, 0.0038971, -0.0017792, 0.00041304, -4.8139e-05, 2.2141e-06),
    10: (5.5483, -0.1125, 0.080522, -0.044093, 0.016648, -0.0048936, 0.0010721, -0.00015058, 1.1513e-05, -3.5685e-07),
    11: (-1.7718, -0.037573, -0.0086898, -0.0021987, 0.0008457, 0.00012978, -6.6497e-05, 8.8825e-06, -5.2517e-07, 1.193e-08),
    12: (-4.8487, 0.068001, -0.068821, 0.023401, -0.0049157, 0.00073133, -7.7095e-05, 5.3507e-06, -2.1443e-07, 3.7092e-09),
    13: (-3.4411, -0.040734, 0.019325, -0.0044985, 0.00077238, -0.00010014, 8.9861e-06, -5.0965e-07, 1.6248e-08, -2.2081e-10),
    14: (-46.465, -0.028268, 0.0147, -0.0051796, 0.001138, -0.00015927, 1.4088e-05, -7.5814e-07, 2.2584e-08, -2.8488e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.98, 0.861, 1.4959),  # 1
    (6.176, 0.184, None),
    (15.855, 0.257, 1.67),
    (10.112, 0.419, None),
    (59.198, 0.238, 2.1552),  # 5
    (25.448, 0.203, None),
    (-98.826, 0.421, 1.4959),
    (388.344, 0.344, None),
    (5.843, 0.377, 1.5584),
    (9.866, 0.335, None),  # 10
    (1.709, 0.337, 1.5168),
    (2.657, 1.181, None),
    (-1.187, 0.544, 1.5168),
    (-2.383, 0.058, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.172, None),  # 16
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
