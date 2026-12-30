"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (9.9347, 0.043318, -0.25124, 1.1222, -2.7652, 3.8315, -2.7429, 0.80007),
    4: (1.7212, 0.043873, -0.41885, 1.8361, 3.909, -54.467, 162.41, -158.44),
    6: (-7.8393, -0.036192, 0.25336, -0.45772, -3.2184, 26.918, -73.41, 77.604),
    8: (9.9899, -0.039427, -0.055212, 0.28053, -0.81812, 1.3269, -0.91448, 0.23291),
    9: (52.6318, -0.053489, -0.025244, 0.031721, -0.0079306, -0.011449, 0.033596, 0.010349),
    10: (-5.2718, -0.04408, -0.059419, 0.096207, -0.13922, 0.078514, -0.024911, 0.0054569),
    11: (0.1233, 0.067171, -0.0029492, -0.010943, 0.0026223, 0.00095348, -0.00027333, 2.1587e-06),
    12: (2.5028, -0.023474, 0.0028717, 0.00034854, -1.1641e-05, -4.7959e-06, 2.0251e-07, 8.8678e-09),
    13: (-8.3779, -0.034044, 0.0044782, -0.00036152, -3.7528e-05, 6.0625e-07, 7.1556e-07, -1.2791e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5519, 0.5526, 1.55),  # 1
    (6.8186, 0.0504, None),
    (4.4071, 0.2215, 1.67),
    (2.2073, 0.0685, None),
    (0.0, 0.0721, None),  # 5
    (-5.6006, 0.3314, 1.55),
    (-2.4776, 0.0492, None),
    (-14.3912, 0.3037, 1.67),
    (-8.2974, 0.742, None),
    (-2.3569, 0.4804, 1.65),  # 10
    (-2.1099, 0.6638, None),
    (-6.7986, 0.4795, 1.54),
    (3.3533, 0.3764, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3748, None),  # 15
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
