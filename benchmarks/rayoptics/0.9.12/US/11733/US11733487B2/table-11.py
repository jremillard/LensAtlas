"""Miniature camera lens, 6 elements, 5.48 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3431, -0.0051529, 0.0015807, -0.0054644, 0.0073544, -0.0082257, 0.006999, -0.0041252, 0.0013924, -0.00020336),
    2: (-32.6617, -0.0043576, 0.018043, -0.058773, 0.12741, -0.16736, 0.13315, -0.063172, 0.01636, -0.0017679),
    3: (-15.5686, -0.0066413, 0.062618, -0.11738, 0.21195, -0.27503, 0.22658, -0.11203, 0.030261, -0.0033971),
    4: (99.0, 0.0011493, 0.056529, 0.012858, -0.24666, 0.61396, -0.79977, 0.59057, -0.23298, 0.038315),
    5: (-28.5295, -0.11841, 0.15662, -0.48643, 1.0456, -1.535, 1.4375, -0.82047, 0.25816, -0.033903),
    6: (-17.7421, -0.10763, 0.064069, -0.028598, -0.12186, 0.27471, -0.29233, 0.17515, -0.056305, 0.0076443),
    7: (94.3262, -0.10194, 0.068287, -0.067829, 0.084121, -0.085434, 0.053171, -0.018346, 0.0031772, -0.0002098),
    8: (87.4786, -0.10263, 0.055827, -0.046028, 0.04754, -0.038909, 0.020537, -0.0062987, 0.0010132, -6.5995e-05),
    9: (-98.2944, -0.020004, -0.017237, 0.015906, -0.0082573, 0.0028485, -0.00074228, 0.00013569, -1.4067e-05, 5.9646e-07),
    10: (-36.9339, -0.059546, 0.028496, -0.015076, 0.0094353, -0.0040403, 0.0010143, -0.00014556, 1.1114e-05, -3.5058e-07),
    11: (-22.7422, -0.2495, 0.12728, -0.038055, 0.0075632, -0.0010091, 8.8906e-05, -4.9521e-06, 1.5795e-07, -2.1987e-09),
    12: (-9.7993, -0.098467, 0.041941, -0.011274, 0.001988, -0.0002351, 1.8193e-05, -8.7244e-07, 2.3448e-08, -2.7119e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9288, 0.9341, 1.55),  # 1
    (8.0447, 0.2126, None),
    (-6.9491, 0.2816, 1.67),
    (-230.2171, 0.345, None),
    (6.2513, 0.2469, 1.62),  # 5
    (6.1746, 0.3216, None),
    (21.2414, 0.32, 1.67),
    (20.5656, 0.5561, None),
    (11.0234, 0.5331, 1.55),
    (-4.7447, 0.7144, None),  # 10
    (14.0396, 0.5, 1.54),
    (1.7639, 0.7024, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2217, None),  # 14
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
