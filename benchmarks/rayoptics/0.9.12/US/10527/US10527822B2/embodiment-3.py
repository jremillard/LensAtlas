"""Miniature camera lens, 7 elements, 3.885 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.2476, -0.028098, -0.0066081, 0.084118, -0.18499, 0.17081, -0.073028, 0.010592),
    2: (-3.762, 0.030473, -0.09534, 0.13502, -0.046703, -0.10733, 0.090424, -0.016815),
    3: (0.77708, -0.061493, 0.0059191, 0.024768, -0.0018867, 0.0074623, -0.018631, -0.0029535),
    4: (0.0, -0.019596, 0.051798, -0.0050446, 0.046396, -0.018767, 0.12931, -0.15114),
    5: (0.0, -0.044323, 0.026315, 0.048014, 0.063501, -0.056449, -0.0054018, -0.018431),
    6: (-16.229, -0.040901, 0.012539, 0.068991, -0.0018277, 0.011357, -0.017797, -0.01431),
    7: (0.0, -0.11182, -0.026655, 0.095441, -0.047722, 0.0055805, 0.0068229, -0.0023834),
    8: (0.0, -0.10817, 0.032911, 0.0049985, 0.0089779, -0.0034556, 8.3799e-05, 0.00070511),
    9: (3.3686, 0.0024671, 0.020522, 0.005616, -0.00089571, 0.00040424, -0.00031422, -7.8545e-06),
    10: (-3.6148, -0.061659, 0.036956, -0.00747, -0.00061176, 6.0373e-05, 0.00012129, -2.8034e-05),
    11: (0.0, -0.020066, 0.0052315, -0.0013503, -6.6212e-05, 4.0898e-05, 0.0, 0.0),
    12: (23.803, -0.010339, -0.0032779, 0.00033557, -5.1018e-06, -8.8497e-07, -2.2004e-06, 5.2458e-07),
    13: (-5.0921, -0.0383, 0.0018973, -0.00032139, -1.8112e-05, 7.1718e-06, 1.1855e-06, 8.6164e-08),
    14: (-4.4358, -0.033814, 0.005082, -0.00049008, -8.6247e-06, 4.8858e-06, -6.6329e-08, -2.5386e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.537, 0.205, 1.6713),  # 1
    (1.214, 0.211, None),
    (1.657, 0.568, 1.729),
    (5.154, 0.387, None),
    (-34.156, 0.433, 1.5346),  # 5
    (-4.621, 0.253, None),
    (-2.642, 0.28, 1.6613),
    (-6.295, 0.065, None),
    (-3.484, 1.032, 1.5352),
    (-1.024, 0.03, None),  # 10
    (361.122, 0.537, 1.8014),
    (11.736, 0.03, None),
    (2.66, 0.3, 1.5352),
    (0.958, 0.594, None),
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
