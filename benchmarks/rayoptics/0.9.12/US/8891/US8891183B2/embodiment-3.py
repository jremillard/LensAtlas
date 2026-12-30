"""Miniature camera lens, 6 elements, 3.62 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0323, -0.051096, -0.044586, -0.070362, 0.044585, -0.006218, 0.0, 0.0),
    2: (-20.0, -0.33042, 0.75048, -1.3477, 1.3466, -0.58225, 0.0, 0.0),
    4: (-20.0, -0.3774, 0.85362, -1.2941, 1.1706, -0.62362, 0.0, 0.0),
    5: (-18.27, -0.24737, -0.054675, 0.056936, -0.34657, 0.40398, -0.15853, 0.0),
    6: (-10.894, -0.16056, -0.23055, -0.11685, 0.30256, -0.23452, 0.25399, 0.0),
    7: (-18.646, -0.10636, -0.2167, 0.026695, 0.13246, -0.16319, 0.17455, 0.0),
    8: (-3.2926, -0.41454, 0.04521, 0.55256, -0.61839, 0.50984, -0.18028, 0.0),
    9: (1.2859, -0.40061, 0.35489, -0.020691, -0.063656, 0.092322, -0.034216, 0.0),
    10: (-9.8794, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-11.073, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.9426, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.586, 0.365, 1.544),  # 1
    (-45.977, -0.04, None),
    (0.0, 0.08, None),
    (4.148, 0.303, 1.544),
    (3.324, 0.207, None),  # 5
    (7.851, 0.348, 1.535),
    (-4.943, 0.314, None),
    (-0.787, 0.25, 1.64),
    (-2.317, 0.03, None),
    (1.41, 0.35, 1.535),  # 10
    (4.167, 0.218, None),
    (1.625, 1.05, 1.535),
    (1.904, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.643, None),  # 15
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
