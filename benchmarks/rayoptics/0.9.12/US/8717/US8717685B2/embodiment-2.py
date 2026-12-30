"""Miniature camera lens, 6 elements, 3.45 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.67117, 0.0040593, 0.0050635, -0.016436, 0.029065, -0.020661, 0.0, 0.0),
    2: (-1.0, -0.10542, 0.35303, -0.52629, 0.37831, -0.11722, 0.0, 0.0),
    4: (-14.632, -0.028718, 0.039503, -0.068649, -0.0028766, -0.032004, 0.0, 0.0),
    5: (-6.0262, -0.03602, 0.019326, -0.009385, -0.073532, 0.020368, 0.020323, 0.0),
    6: (-9.4558, -0.0551, 0.019441, -0.041597, -0.049705, 0.072803, -0.013374, 0.0),
    7: (-23.981, -0.16167, -0.067276, 0.038083, 0.079446, -0.079101, 0.015821, 0.0),
    8: (-5.7417, -0.11758, -0.251, 0.75342, -0.65156, 0.26873, -0.050225, 0.0),
    9: (-0.49988, -0.069721, -0.0018216, 0.26259, -0.23476, 0.088601, -0.011916, 0.0),
    10: (-7.9072, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (0.23493, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-15.488, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-3.7294, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.019, 0.445, 1.544),  # 1
    (-18.587, 0.059, None),
    (0.0, 0.043, None),
    (1.717, 0.24, 1.64),
    (1.302, 0.299, None),  # 5
    (10.648, 0.722, 1.544),
    (-2.748, 0.162, None),
    (-1.004, 0.25, 1.64),
    (-1.794, 0.084, None),
    (1.275, 0.28, 1.535),  # 10
    (3.239, 0.696, None),
    (2.404, 0.369, 1.535),
    (1.264, 0.492, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.262, None),  # 15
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
