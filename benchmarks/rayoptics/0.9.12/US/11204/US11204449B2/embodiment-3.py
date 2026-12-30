"""Miniature camera lens, 6 elements, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.024693, -0.0016208, 0.0039839, -0.0076458, 0.0077309, -0.004321, 0.0012472, -0.00015108, 0.0, 0.0),
    2: (-4.1685, -0.036865, 0.025932, -0.01632, 0.012705, -0.0089581, 0.0033698, -0.00049665, 0.0, 0.0),
    3: (-8.1196, -0.056288, 0.062118, -0.041246, 0.028351, -0.016914, 0.0059709, -0.0008432, 0.0, 0.0),
    4: (0.98025, -0.024457, 0.037251, 0.007433, -0.038331, 0.038776, -0.01815, 0.0035172, 0.0, 0.0),
    5: (7.7438, -0.051787, 0.031582, -0.05168, 0.048985, -0.029921, 0.010033, -0.0014467, 0.0, 0.0),
    6: (5.6495, -0.067731, 0.044276, -0.040894, 0.020404, -0.0058395, 0.0005312, 5.8338e-05, 0.0, 0.0),
    7: (-1.5765, -0.094143, 0.042193, -0.029195, 0.018094, -0.0075547, 0.0016524, -0.00014813, 0.0, 0.0),
    8: (-12.148, -0.078195, 0.021956, -0.011687, 0.0061908, -0.001667, 0.0002148, -1.0856e-05, 0.0, 0.0),
    9: (11.702, 0.0046486, -0.020158, 0.0092864, -0.0035527, 0.00096254, -0.00016608, 1.8301e-05, -1.2073e-06, 3.6066e-08),
    10: (-3.9231, 0.03322, -0.032667, 0.016943, -0.0054602, 0.0011053, -0.00013436, 8.8902e-06, -2.4874e-07, 3.948e-10),
    11: (-0.056369, -0.07225, 0.023177, -0.0029581, 0.0002071, -1.6332e-05, 2.3449e-06, -2.3393e-07, 1.163e-08, -2.2755e-10),
    12: (-9.7952, -0.054268, 0.020451, -0.0054821, 0.0010093, -0.00012925, 1.1282e-05, -6.392e-07, 2.119e-08, -3.11e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.128, 1.2, 1.5439),  # 1
    (8.209, 0.107, None),
    (11.203, 0.3, 1.6713),
    (4.684, 0.432, None),
    (8.668, 0.355, 1.5835),  # 5
    (7.004, 0.257, None),
    (6.342, 0.324, 1.615),
    (8.379, 0.568, None),
    (25.576, 0.728, 1.5439),
    (-2.471, 0.418, None),  # 10
    (-5.717, 0.612, 1.5352),
    (2.299, 0.3, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.688, None),  # 14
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
out["f"] = focal_length(lens)
print(json.dumps(out))
