"""Miniature camera lens, 6 elements, 6.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0097973, -0.0060176, 0.0098803, -0.014571, 0.018091, -0.01406, 0.0062932, -0.0014873, 0.00014263),
    2: (0.0, 0.0024857, -0.06765, 0.16175, -0.22626, 0.20991, -0.12805, 0.04906, -0.010641, 0.00098863),
    3: (-0.051, 0.015216, -0.060378, 0.15343, -0.23347, 0.23319, -0.15356, 0.063198, -0.014532, 0.0013957),
    4: (-6.6189, -0.036596, 0.044789, 0.0020284, -0.079811, 0.092336, -0.044992, 0.0085683, 0.00014936, -0.00017492),
    5: (23.1256, -0.032348, 0.044209, 0.043794, -0.15582, 0.17305, -0.095257, 0.025966, -0.0028021, 0.0),
    6: (3.6283, -0.0058647, 0.060023, -0.18532, 0.60252, -1.2159, 1.5091, -1.1174, 0.45414, -0.078183),
    8: (19.9866, -0.066061, -0.066236, 0.36699, -0.8778, 1.3597, -1.3249, 0.7925, -0.26678, 0.03875),
    9: (65.5573, -0.075979, -0.027305, 0.14744, -0.26442, 0.31171, -0.22666, 0.10137, -0.026167, 0.0030495),
    10: (30.9467, -0.00294, -0.058343, 0.059146, -0.071276, 0.061994, -0.036713, 0.013052, -0.0024216, 0.00017904),
    11: (0.0, 0.021716, -0.051564, 0.034639, -0.021115, 0.0090454, -0.0029089, 0.00063324, -7.6382e-05, 3.7418e-06),
    12: (23.6006, -0.19053, 0.094295, -0.033423, 0.0088146, -0.0021099, 0.00039886, -4.6499e-05, 2.8457e-06, -6.985e-08),
    13: (-13.1688, -0.12519, 0.060729, -0.020347, 0.0044705, -0.00065031, 5.9256e-05, -3.1808e-06, 9.1082e-08, -1.0654e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8543, 0.3428, 1.55),  # 1
    (3.8913, 0.12, None),
    (2.2201, 0.7937, 1.55),
    (12.6196, 0.03, None),
    (7.6061, 0.342, 1.67),  # 5
    (2.9788, 0.3449, None),
    (0.0, 0.5227, None),
    (14.0915, 0.2375, 1.55),
    (11.6474, 0.875, None),
    (-9.0406, 0.4869, 1.67),  # 10
    (-4.3439, 0.6724, None),
    (11.1397, 0.2472, 1.55),
    (2.4099, 0.9712, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
