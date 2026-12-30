"""Miniature camera lens, 6 elements, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-55.503, -0.147, 0.21937, -0.37646, 0.31324, 0.048749, -0.2604, 0.10601),
    2: (-27.532, -0.33797, 0.2125, -0.014635, 0.056901, -0.32605, 0.298, -0.088697),
    3: (-6.1613, -0.22036, -0.27491, 0.36987, 0.080348, -0.22225, -0.48561, 0.50454),
    4: (-2.4321, -0.26133, -0.24029, 0.36076, -0.053565, -0.20523, -0.013254, 0.13212),
    5: (0.5023, -0.2442, 0.10023, -0.043782, 0.020302, -0.20017, 0.23962, -0.099321),
    6: (99.395, -0.019755, 0.10023, -0.05538, 0.0089305, -0.01354, -0.043263, 0.034271),
    7: (-0.18759, -0.14763, 0.0405, 0.035562, 0.025052, -0.017954, -0.020469, 0.00050169),
    8: (3.0593, -0.18379, 0.10666, 0.0095575, 0.014726, 0.0099784, 0.0025622, -0.0063302),
    9: (7.2219, 0.014736, -0.01713, 0.023787, -0.0016426, -0.0058364, -0.0016503, 0.0020736),
    10: (-4.8837, -0.02101, 0.052892, -0.013563, -0.0035509, 0.00052658, 0.00035345, -3.0884e-05),
    11: (-4.778, -0.046853, 0.0098313, -0.0003739, -0.00012591, 2.7123e-06, 4.0169e-06, -4.3226e-07),
    12: (-3.9337, -0.040927, 0.0085791, -0.00090113, -2.5853e-05, 1.4944e-05, -8.2964e-07, -3.7494e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.181, 0.215, 1.5352),  # 1
    (2.412, 0.092, None),
    (1.379, 0.215, 1.6613),
    (1.305, 0.035, None),
    (1.393, 0.53, 1.5352),  # 5
    (-10.76, 0.595, None),
    (-1.985, 0.257, 1.6613),
    (-3.976, 0.23, None),
    (-4.047, 0.452, 1.5352),
    (-0.908, 0.049, None),  # 10
    (1.247, 0.35, 1.7015),
    (0.659, 1.38, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
