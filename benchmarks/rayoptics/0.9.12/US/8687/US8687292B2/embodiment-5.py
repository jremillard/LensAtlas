"""Miniature camera lens, 6 elements, 3.41 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.46773, -0.12665, 0.2834, -0.52068, 0.40014, -0.15759, 0.0, 0.0),
    2: (-7.6158, -0.13674, 0.8788, -1.9359, 2.0133, -0.78813, 0.0, 0.0),
    4: (-4.2382, -0.17794, 0.76429, -1.5854, 1.5983, -0.4518, 0.0, 0.0),
    5: (-1.4083, -0.17013, -0.041169, 0.14993, -0.20069, -0.092114, 0.64017, 0.0),
    6: (-1.131, -0.28012, -0.068685, -0.0381, 0.2434, 0.2483, -0.31858, 0.0),
    7: (-6.7985, -0.26845, -0.13804, 0.033581, 0.24922, -0.095127, -0.044062, 0.0),
    8: (-2.8534, -0.34035, 0.10709, 0.49964, -0.66882, 0.5336, -0.18356, 0.0),
    9: (0.13718, -0.29922, 0.34277, 0.016235, -0.11904, 0.046393, 0.014629, 0.0),
    10: (-8.7808, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (2.9953, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-11.642, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.4477, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.146, 0.212, 1.64),  # 1
    (1.515, 0.18, None),
    (0.0, -0.116, None),
    (1.405, 0.435, 1.544),
    (-80.173, 0.319, None),  # 5
    (-8.811, 0.389, 1.544),
    (-4.597, 0.238, None),
    (-0.851, 0.25, 1.64),
    (-1.745, 0.03, None),
    (1.792, 0.35, 1.544),  # 10
    (4.466, 0.169, None),
    (1.702, 1.15, 1.544),
    (1.724, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.474, None),  # 15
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
