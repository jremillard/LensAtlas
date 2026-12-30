"""Miniature camera lens, 6 elements, 3.66 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.448, -0.01459, 0.061853, -0.21829, 0.29158, -0.17506, 0.0, 0.0),
    2: (-19.927, -0.277, 0.66002, -1.1607, 1.233, -0.6476, 0.0, 0.0),
    4: (-18.841, -0.31227, 0.63095, -0.92024, 0.98661, -0.81862, 0.0, 0.0),
    5: (-13.316, -0.20014, 0.027874, 0.074832, -0.30239, -0.28393, 0.3368, 0.0),
    6: (-20.0, -0.17387, -0.23567, 0.32134, -0.20288, -0.98689, 1.2906, 0.0),
    7: (-14.925, -0.22744, -0.15607, 0.19249, -0.026295, -0.37794, 0.42243, 0.0),
    8: (-4.6061, -0.27912, -0.038603, 0.39895, -0.68981, 0.57554, -0.15985, 0.0),
    9: (-0.32562, -0.10861, 0.078138, 0.064425, -0.10972, 0.061316, -0.0073865, 0.0),
    10: (-6.7958, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (-0.55821, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-20.0, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.5612, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.977, 0.393, 1.544),  # 1
    (7.007, 0.021, None),
    (0.0, 0.082, None),
    (2.22, 0.258, 1.544),
    (1.901, 0.194, None),  # 5
    (16.2, 0.426, 1.544),
    (-2.359, 0.252, None),
    (-0.953, 0.483, 1.64),
    (-2.055, 0.05, None),
    (1.387, 0.26, 1.535),  # 10
    (3.018, 0.731, None),
    (2.531, 0.4, 1.535),
    (1.302, 0.492, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.373, None),  # 15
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
