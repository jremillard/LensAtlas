"""Miniature camera lens, 6 elements, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.063924, -0.0010006, -0.0080091, -0.00016555, 0.026617, -0.0705, 0.06796, -0.022801, -0.0031375, 0.0022158),
    2: (126.25, -0.081229, 0.13595, -0.13262, 0.070119, -0.02286, 0.007534, -0.0031107, -0.00042862, 0.00023368),
    3: (8.0662, -0.20485, 0.31663, -0.13591, -0.47228, 1.3192, -1.793, 1.4143, -0.59848, 0.10303),
    4: (-6.4584, -0.1357, 0.24367, -0.18579, -0.026354, 0.12874, -0.019902, -0.046184, -0.041452, 0.061956),
    5: (-362.98, -0.035332, -0.39206, 1.8921, -6.3538, 13.001, -16.738, 13.264, -5.9812, 1.1898),
    6: (1150.0, -0.23168, -0.043272, 0.4773, -1.4484, 2.1827, -2.0295, 1.2129, -0.42533, 0.062931),
    7: (0.0, -0.36175, 0.1823, 0.085349, -0.22549, 0.22579, -0.32209, 0.37169, -0.15442, 0.0088532),
    8: (0.0, -0.25994, 0.084539, 0.15316, -0.23952, 0.16786, -0.069444, 0.017899, -0.0058542, 0.0043639),
    9: (0.0, -0.062747, -0.12197, 0.046606, 0.083528, -0.13077, 0.072807, -0.023641, 0.0051743, -0.00071325),
    10: (-2.5766, 0.04957, -0.11368, 0.066785, -0.016731, 0.0098112, -0.0060995, 0.0016548, -0.0002245, 1.489e-05),
    11: (-2.8303, -0.17336, 0.0767, -0.0092205, -0.00091625, 0.00020876, 3.1998e-05, -1.0785e-05, 1.0231e-06, -3.6595e-08),
    12: (-18.066, -0.13093, 0.065668, -0.025361, 0.0065273, -0.0010953, 0.00011131, -6.4101e-06, 1.7995e-07, 4.6474e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.754, 0.626, 1.5439),  # 1
    (15.887, 0.115, None),
    (4.682, 0.22, 1.6713),
    (2.495, 0.294, None),
    (8.068, 0.328, 1.5439),  # 5
    (38.142, 0.134, None),
    (-5.799, 0.341, 1.6713),
    (-17.114, 0.31, None),
    (-20.082, 0.482, 1.5439),
    (-1.562, 0.542, None),  # 10
    (-4.016, 0.274, 1.5352),
    (2.309, 0.629, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.5, None),  # 14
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
