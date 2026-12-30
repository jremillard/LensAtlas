"""Miniature camera lens, 6 elements, 3.04 mm, f/2.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.1744, -0.062158, 0.28439, 0.12869, -2.8798, 6.1201, -4.4668),
    2: (-12.936, -0.37597, 1.7233, -3.3631, 0.85363, 2.124, -1.3402),
    4: (-6.7519, -0.30966, 1.3013, -3.4194, -1.2213, 16.924, -24.425),
    5: (-5.0129, -0.21361, 0.30886, -0.95428, 1.1113, -2.136, 1.4138),
    6: (-2.1551, -0.20676, 0.018109, -0.13617, -0.37572, 0.73357, -0.043708),
    7: (-1.5639, 0.0053237, -0.34528, 0.082335, 0.043945, 0.23048, -0.090158),
    8: (-1.29, 0.62228, -1.3438, 2.2969, -2.6049, 1.8166, -0.6283),
    9: (-4.0561, 0.25011, -0.40686, 0.68267, -0.67325, 0.33052, -0.056697),
    10: (-3.8033, -0.30161, 0.28162, -0.19705, 0.032174, 0.011505, -0.0019889),
    11: (-3.2996, -0.079789, -0.017721, 0.226, -0.22372, 0.082432, -0.010459),
    12: (-11.992, -0.031058, 0.042113, -0.023969, 0.0012799, 0.0010673, -0.00061624),
    13: (-9.6254, -0.065556, 0.02526, -0.0090337, 0.0020805, -0.00031568, 2.0071e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.827, 0.306, 1.585),  # 1
    (1.627, 0.091, None),
    (0.0, -0.008, None),
    (1.009, 0.285, 1.544),
    (1.2, 0.124, None),  # 5
    (2.331, 0.556, 1.544),
    (-1.927, 0.125, None),
    (-0.818, 0.325, 1.64),
    (-1.532, 0.165, None),
    (-100.0, 0.711, 1.544),  # 10
    (-0.692, 0.035, None),
    (-1.438, 0.68, 1.585),
    (1.254, 0.514, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.246, None),  # 15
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
