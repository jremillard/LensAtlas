"""Miniature camera lens, 6 elements, 3.42 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.9507, -0.11293, 0.28449, -0.46548, 0.3651, -0.15706, 0.0, 0.0),
    2: (-8.6503, -0.12445, 0.94021, -1.9379, 2.0158, -0.78278, 0.0, 0.0),
    4: (-5.1197, -0.17413, 0.79717, -1.6134, 1.5677, -0.44901, 0.0, 0.0),
    5: (0.0, -0.18964, -0.1216, 0.2851, -0.33838, -0.10314, 0.6573, 0.0),
    6: (0.0, -0.2566, -0.085578, -0.16372, 0.36027, 0.24226, -0.30268, 0.0),
    7: (-10.237, -0.2611, -0.09516, -0.021757, 0.26441, -0.094393, -0.045524, 0.0),
    8: (-2.5822, -0.33405, 0.13688, 0.49723, -0.68533, 0.53047, -0.1828, 0.0),
    9: (-0.065846, -0.28652, 0.32868, 0.012654, -0.11047, 0.043996, 0.01374, 0.0),
    10: (-9.7922, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-20.0, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.3875, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.095, 0.227, 1.633),  # 1
    (1.453, 0.195, None),
    (0.0, -0.131, None),
    (1.296, 0.441, 1.544),
    (11.56, 0.26, None),  # 5
    (-27.789, 0.412, 1.544),
    (-3.699, 0.244, None),
    (-0.802, 0.284, 1.634),
    (-1.725, 0.03, None),
    (1.609, 0.35, 1.544),  # 10
    (5.126, 0.239, None),
    (2.289, 1.17, 1.544),
    (1.818, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.382, None),  # 15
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
