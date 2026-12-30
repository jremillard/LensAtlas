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
    2: (-0.18116, 0.00050932, -7.2953e-05, 0.0002644, -0.00012456, 2.3814e-05, -1.703e-06, 0.0, 0.0, 0.0),
    3: (2.8181, -0.17532, 0.21428, -0.15362, 0.072608, -0.023602, 0.005257, -0.0007644, 6.4904e-05, -2.4257e-06),
    4: (-9.6363, -0.17139, 0.20786, -0.1309, 0.051395, -0.013761, 0.0027345, -0.00040652, 3.9396e-05, -1.7627e-06),
    5: (-8.6012, -0.066421, 0.066628, -0.021231, -0.0043523, 0.004664, -0.000864, -7.868e-05, 4.0066e-05, -3.3224e-06),
    6: (10.0, 0.022019, -0.025976, 0.036288, -0.029841, 0.014503, -0.0041357, 0.00067597, -5.7937e-05, 1.9636e-06),
    7: (9.8496, 0.10133, -0.15497, 0.13649, -0.076618, 0.029138, -0.0074967, 0.001238, -0.00011767, 4.8801e-06),
    8: (-5.9945, 0.063273, -0.17487, 0.1755, -0.10298, 0.039856, -0.010503, 0.0018239, -0.00018741, 8.587e-06),
    9: (-4.5486, -0.0055335, -0.048781, 0.054969, -0.027495, 0.0073445, -0.0010356, 6.1975e-05, 0.0, 0.0),
    10: (-20.0, -0.016813, -0.017595, 0.011521, -0.0035401, 0.00034281, 0.0, 0.0, 0.0, 0.0),
    11: (-10.0, -0.012907, -0.014784, 0.0091718, -0.002997, 0.00052372, -5.5815e-05, 4.9903e-06, 0.0, 0.0),
    12: (-1.9783, 0.024872, -0.03065, 0.017884, -0.0077303, 0.0016885, -3.7674e-05, -5.4717e-05, 7.2085e-06, 0.0),
    13: (-4.819, -0.012416, 0.0017626, -0.0040981, 0.0041437, -0.0024292, 0.00075855, -0.00012063, 7.7199e-06, 0.0),
    14: (-9.6507, -0.096522, 0.034262, -0.016869, 0.0078028, -0.002783, 0.00065138, -8.5859e-05, 4.7566e-06, 0.0),
    15: (-9.8669, -0.063234, 0.019624, -0.0065763, 0.0016884, -0.00025306, 1.9002e-05, -4.6907e-07, -8.8144e-09, 0.0),
    16: (9.3086, -0.03367, 0.014381, -0.0053916, 0.0012344, -0.0001471, 6.9572e-06, 1.9434e-07, -3.1826e-08, 8.8301e-10),
    17: (0.30841, -0.039305, 0.013917, -0.0045205, 0.0010066, -0.00014967, 1.4917e-05, -9.6589e-07, 3.6431e-08, -5.9747e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.033, None),  # 1
    (3.125, 1.231, 1.5444),
    (5.22, 0.076, None),
    (2.548, 0.3, 1.68),
    (2.803, 0.303, None),  # 5
    (10.251, 1.011, 1.5444),
    (-22.869, 0.1, None),
    (10.191, 0.323, 1.68),
    (4.496, 0.64, None),
    (13.274, 0.403, 1.68),  # 10
    (11.159, 0.721, None),
    (-4.628, 0.526, 1.68),
    (-3.824, 0.05, None),
    (9.694, 0.5, 1.5444),
    (5.319, 1.155, None),  # 15
    (-15.361, 0.566, 1.5444),
    (16.124, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.625, None),  # 19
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
out["bf"] = focus(lens)
print(json.dumps(out))
