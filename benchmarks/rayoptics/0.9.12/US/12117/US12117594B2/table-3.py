"""Miniature camera lens, 7 elements, 6.5 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.07, 0.0135, -0.00289, 0.00443, -0.00444, 0.00281, -0.00111, 0.000263, -3.44e-05, 1.92e-06),
    2: (-24.6, -0.00718, 0.00502, -0.0025, 0.0015, -0.000984, 0.000464, -0.000131, 1.95e-05, -1.17e-06),
    3: (-21.2, -0.0258, 0.0109, -0.00104, -0.0025, 0.00226, -0.00102, 0.000271, -4.06e-05, 2.74e-06),
    4: (-8.03, -0.018, 0.00748, 0.000727, -0.00583, 0.00738, -0.00539, 0.00236, -0.000564, 5.7e-05),
    5: (-38.8, -0.0165, 0.000658, -0.00422, -0.000874, 0.00585, -0.00592, 0.00291, -0.000724, 7.34e-05),
    6: (98.0, -0.0215, 0.00196, -0.00188, -0.00405, 0.00593, -0.00364, 0.00123, -0.000222, 1.7e-05),
    7: (60.2, -0.055, 0.0427, -0.0486, 0.0376, -0.0204, 0.00771, -0.00187, 0.000255, -1.46e-05),
    8: (-51.4, -0.0689, 0.058, -0.0442, 0.0221, -0.00761, 0.00186, -0.000307, 3.04e-05, -1.32e-06),
    9: (67.7, -0.0566, 0.0582, -0.0327, 0.0107, -0.00226, 0.000331, -3.5e-05, 2.48e-06, -8.66e-08),
    10: (-1.48, 0.00551, -0.00111, -0.000126, -0.000263, 0.000159, -4.06e-05, 6.37e-06, -5.72e-07, 2.14e-08),
    11: (-5.1, 0.0514, -0.0304, 0.00955, -0.00231, 0.000405, -4.68e-05, 3.25e-06, -1.17e-07, 1.6e-09),
    12: (7.57, 0.04, -0.0188, 0.00426, -0.000693, 8.18e-05, -6.81e-06, 3.75e-07, -1.2e-08, 1.69e-10),
    13: (-44.2, -0.0395, 0.00279, 0.00088, -0.00026, 3.42e-05, -2.61e-06, 1.18e-07, -2.96e-09, 3.16e-11),
    14: (-5.14, -0.0307, 0.00605, -0.000981, 0.000114, -8.34e-06, 3.72e-07, -9.56e-09, 1.26e-10, -6.14e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1958, 0.945, 1.55),  # 1
    (19.2147, 0.2395, None),
    (7.741, 0.3417, 1.67),
    (4.3507, 0.4743, None),
    (16.6984, 0.6306, 1.54),  # 5
    (-30.3682, 0.4987, None),
    (-15.8422, 0.5082, 1.67),
    (60.7049, 0.3796, None),
    (-21.2331, 0.9333, 1.55),
    (-3.2078, 0.1, None),  # 10
    (11.6728, 0.8704, 1.54),
    (11.3685, 0.8116, None),
    (4.9836, 0.6, 1.54),
    (1.8496, 0.5253, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5318, None),  # 16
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
