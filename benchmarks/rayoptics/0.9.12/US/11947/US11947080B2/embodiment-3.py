"""Miniature camera lens, 7 elements, 6.139 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1717, -0.0034998, -9.7647e-06, -0.0012532, 0.00080922, -0.00042262, 0.00012605, -2.3604e-05, 2.392e-06, -8.5755e-08),
    2: (-199.0, -0.010603, 0.00059343, 0.00013623, -0.00040791, 0.00017411, -4.9909e-05, 9.9943e-06, -1.0188e-06, 1.8588e-08),
    3: (8.0628, -0.019833, 0.0039875, 0.00081297, -0.00025566, -9.5724e-05, 0.00011507, -3.6635e-05, 5.7816e-06, -3.2163e-07),
    4: (6.148, -0.016519, 0.0011267, 0.00085853, 0.00059254, -0.0010783, 0.00068591, -0.0002241, 3.757e-05, -2.2372e-06),
    5: (-2.7574, -0.027244, -0.00070917, -0.0038792, 0.0044323, -0.003229, 0.0015876, -0.00047002, 7.8654e-05, -5.8888e-06),
    6: (-145.4, -0.019105, 0.024142, -0.035862, 0.024951, -0.0097034, 0.0022471, -0.00030396, 2.363e-05, -9.7673e-07),
    7: (-198.81, -0.025194, 0.048272, -0.060041, 0.042032, -0.017656, 0.0045943, -0.00073358, 6.6638e-05, -2.6076e-06),
    8: (13.643, -0.032325, 0.01224, -0.008442, 0.0046005, -0.0016089, 0.00034668, -4.409e-05, 2.6678e-06, -2.8744e-08),
    9: (-29.392, -0.0083454, -0.0060874, 0.0070818, -0.0058065, 0.0026274, -0.0007125, 0.00011564, -1.0427e-05, 3.9629e-07),
    10: (-14.811, -0.044555, 0.021865, -0.0093127, 0.0023075, -0.00035261, 3.2628e-05, -1.6482e-06, 1.5615e-08, 1.8639e-09),
    11: (-6.0447, -0.017756, 0.0071342, -0.0033913, 0.0010004, -0.00024198, 4.1969e-05, -4.5754e-06, 2.7209e-07, -6.8222e-09),
    12: (49.546, 0.022992, -0.012125, 0.0039643, -0.0010813, 0.00020161, -2.4069e-05, 1.7531e-06, -7.0466e-08, 1.1914e-09),
    13: (0.5281, -0.04844, 0.01321, -0.0022644, 0.00028687, -2.4539e-05, 1.3502e-06, -4.5799e-08, 8.7457e-10, -7.237e-12),
    14: (-17.355, -0.019553, 0.0032462, -0.00030501, 1.149e-05, 5.177e-07, -7.8837e-08, 3.5999e-09, -7.3998e-11, 5.5782e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.419, 1.3, 1.4959),  # 1
    (28.786, 0.19, None),
    (7.902, 0.309, 1.67),
    (6.545, 0.622, None),
    (34.379, 0.516, 1.67),  # 5
    (13.135, 0.084, None),
    (975.601, 0.979, 1.5444),
    (-20.49, 0.339, None),
    (3.583, 0.389, 1.64),
    (2.803, 0.369, None),  # 10
    (2.996, 0.849, 1.5444),
    (29.95, 1.563, None),
    (-6.441, 0.229, 1.5444),
    (5.477, 0.268, None),
    (0.0, 0.24, 1.5168),  # 15
    (0.0, 0.186, None),  # 16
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
