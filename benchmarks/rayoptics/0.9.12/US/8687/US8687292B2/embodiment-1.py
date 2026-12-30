"""Miniature camera lens, 6 elements, 3.48 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.16472, -0.12919, 0.30549, -0.51378, 0.37786, -0.15706, 0.0, 0.0),
    2: (-7.5791, -0.13043, 0.89705, -1.8374, 1.8588, -0.78278, 0.0, 0.0),
    4: (-4.8717, -0.16992, 0.79677, -1.578, 1.5716, -0.44901, 0.0, 0.0),
    5: (0.0, -0.15859, -0.070775, 0.2379, -0.25295, -0.10314, 0.6573, 0.0),
    6: (0.0, -0.2687, -0.037395, -0.033031, 0.21918, 0.24226, -0.30268, 0.0),
    7: (1.3127, -0.27551, -0.076013, -0.018623, 0.26555, -0.094393, -0.045524, 0.0),
    8: (-2.9075, -0.3511, 0.10562, 0.50913, -0.67679, 0.53047, -0.1828, 0.0),
    9: (0.16868, -0.30448, 0.33875, 0.019305, -0.12167, 0.047918, 0.013705, 0.0),
    10: (-9.2581, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-15.378, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.3992, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.04, 0.205, 1.634),  # 1
    (1.405, 0.204, None),
    (0.0, -0.143, None),
    (1.338, 0.452, 1.544),
    (2824.909, 0.32, None),  # 5
    (-8.719, 0.401, 1.544),
    (-4.662, 0.235, None),
    (-0.884, 0.25, 1.634),
    (-1.808, 0.03, None),
    (1.667, 0.35, 1.544),  # 10
    (4.749, 0.222, None),
    (2.043, 1.148, 1.544),
    (1.743, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.435, None),  # 15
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
