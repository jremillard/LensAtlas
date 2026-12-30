"""Miniature camera lens, 5 elements, 3.898 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.28107, -0.0098053, 0.01859, -0.1104, 0.13534, -0.10474, 0.018653),
    3: (-80.06, -0.0057905, -0.047169, -0.024152, 0.057792, -0.088765, 0.047504),
    5: (-21.504, 0.026715, -0.044302, 0.067033, -0.024101, -0.041691, -0.0082438),
    6: (70.189, -0.069953, -0.085577, 0.18094, -5.7259e-05, 0.0087223, -0.036852),
    7: (-60.005, -0.074399, -0.026116, 0.052296, -0.049755, 0.067901, -0.019433),
    8: (-18.655, -0.0033446, -0.07179, -0.0066175, -0.0089456, 0.022171, -0.02689),
    9: (1.5137, 0.10604, -0.073322, 0.055022, -0.0084821, -0.010929, 0.0081085),
    10: (-14.57, -0.11596, 0.013253, 0.0056823, -0.00083948, -0.00011601, 1.9781e-05),
    11: (-5.2982, -0.072092, 0.021715, -0.0057575, 0.00093318, -8.6905e-05, 3.9676e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (1.7298, 0.65, 1.5441),
    (-5.6536, 0.0858, None),
    (0.0, 0.24, 1.6504),
    (2.7966, 0.296, None),  # 5
    (-7.738, 0.3657, 1.5441),
    (-2.9529, 0.2025, None),
    (-1.8118, 0.36, 1.6504),
    (-2.1093, 0.6028, None),
    (2.11, 0.7352, 1.5348),  # 10
    (1.2817, 0.2669, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.6738, None),  # 13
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
