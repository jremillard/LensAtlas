"""Miniature camera lens, 6 elements, 3.97 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.091263, -0.011722, 0.021259, -0.056511, -0.0091757, 0.07142, -0.062451, 0.0),
    3: (-30.0, -0.042551, 0.00046027, -0.073575, -0.010768, 0.046819, -0.018693, 0.0),
    4: (-28.746, -0.030626, 0.11853, -0.10032, -0.12878, 0.20527, -0.063014, 0.0),
    5: (-30.0, 0.016387, 0.099822, 0.017614, -0.20723, 0.23407, -0.078244, 0.0),
    6: (-1.7079, -0.155, 0.012161, 0.022829, -0.089234, 0.039046, 0.0032983, 0.0),
    7: (-30.0, -0.055605, -0.036769, -0.011646, -0.019074, 0.0068854, 0.002647, 0.0),
    8: (-8.1482, -0.099455, 0.0064068, 0.019142, -0.053749, -0.023459, 0.089452, -0.038015),
    9: (0.6862, -0.17032, 0.072072, -0.0091827, 0.020914, -0.0039963, -0.0021773, 0.00050481),
    10: (-9.0254, -0.18476, -0.10849, 0.20092, -0.057594, -0.013515, 0.0043002, 0.0002777),
    11: (-0.48985, 0.032122, -0.057075, 0.022003, 0.010871, -0.0024973, -0.0025143, 0.00067855),
    12: (-29.874, -0.16998, 0.072459, -0.042079, 0.020922, -0.0058598, 0.00085458, -5.096e-05),
    13: (-5.9733, -0.061886, 0.025216, -0.0092237, 0.0023335, -0.00038373, 3.5257e-05, -1.3318e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.187, None),  # 1
    (1.746, 0.769, 1.544),
    (-10.818, 0.126, None),
    (-3.373, 0.233, 1.64),
    (13.453, 0.228, None),  # 5
    (3.218, 0.38, 1.53),
    (12.152, 0.229, None),
    (-2.792, 0.555, 1.544),
    (-2.068, 0.205, None),
    (-1.347, 0.321, 1.53),  # 10
    (-1.689, 0.03, None),
    (2.169, 0.953, 1.544),
    (1.279, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.367, None),  # 15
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
