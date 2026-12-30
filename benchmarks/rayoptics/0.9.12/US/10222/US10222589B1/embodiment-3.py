"""Miniature camera lens, 7 elements, 3.892 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.8408, -0.037603, 0.0058724, -0.010411, -0.050083, 0.058251, -0.029273, 0.0075111),
    2: (-4.2372, 0.020404, -0.084225, 0.01735, 0.019689, -0.00764, 0.024803, -0.025407),
    3: (-0.071191, -0.051947, 0.026081, -0.0024414, 0.0081616, 0.033905, 0.0042021, -0.02311),
    4: (0.0, -0.025514, 0.014089, -0.030643, 0.055923, -0.02139, -0.014999, 0.039263),
    5: (0.0, -0.021211, -0.1315, 0.088166, -0.086809, -0.051815, -0.034272, 0.21396),
    6: (-8.385, 0.00069719, -0.092459, -0.087958, 0.17, -0.18073, -0.27247, 0.46859),
    7: (0.0, -0.12455, -0.039788, 0.024809, -0.0060246, -0.12512, 0.0093136, 0.1591),
    8: (0.0, -0.11096, 0.024345, -0.01423, 0.0061472, 0.0073937, -0.002237, -9.9828e-05),
    9: (10.665, -0.001361, 0.011, -0.0045763, -0.00065477, 0.0011514, 5.4235e-05, -4.6849e-05),
    10: (-3.7358, -0.040642, 0.031853, -0.0063314, -0.00049727, 6.5415e-05, 0.00010413, 2.3026e-05),
    11: (0.0, -0.021376, 0.002418, -0.0014248, -0.00021143, -2.8226e-05, 2.4003e-05, 5.0943e-06),
    12: (-16.312, -0.0038129, -0.005913, 0.00059462, 1.0401e-05, -5.231e-07, -5.472e-07, 1.1577e-07),
    13: (-5.6752, -0.035865, 0.00075261, 0.00029, 2.7343e-05, -3.4427e-07, -5.2594e-07, 1.3173e-08),
    14: (-4.8837, -0.038432, 0.0052832, -0.00042865, 1.1804e-06, 8.3539e-08, -5.82e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.686, 0.205, 1.6713),  # 1
    (1.322, 0.054, None),
    (1.755, 0.651, 1.729),
    (7.148, 0.272, None),
    (-121.415, 0.3, 1.5346),  # 5
    (-6.208, 0.188, None),
    (-2.446, 0.28, 2.0018),
    (-3.952, 0.315, None),
    (-6.022, 0.987, 1.5346),
    (-0.95, 0.03, None),  # 10
    (-16.625, 0.406, 1.5346),
    (2.617, 0.03, None),
    (1.934, 0.32, 1.5346),
    (0.927, 0.596, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
