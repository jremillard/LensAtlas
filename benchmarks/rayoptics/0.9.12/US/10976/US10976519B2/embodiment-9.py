"""Miniature camera lens, 7 elements, 3.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-7.8217, 0.084469, -0.10041, 0.047595, -0.011874, 0.001683, -0.00013802, 6.3043e-06, -1.405e-07, 1.0079e-09),
    3: (-7.7865, 0.039959, -0.115, 0.024701, 0.078002, -0.067788, 0.024694, -0.0046696, 0.00045026, -1.7525e-05),
    4: (-4.5772, 0.03033, -0.009704, -0.089713, 0.17228, -0.1247, 0.045437, -0.0089282, 0.00090558, -3.7279e-05),
    5: (93.5488, 0.086057, -0.19225, 0.1585, -0.07591, 0.0241, -0.0052269, 0.0007462, -6.2642e-05, 2.3129e-06),
    6: (57.7835, 0.023913, -0.12474, 0.10673, -0.043169, 0.010024, -0.001412, 0.00011936, -5.5736e-06, 1.1055e-07),
    7: (-11.8311, 0.023818, 0.027536, -0.11709, 0.33065, -0.53789, 0.53176, -0.30867, 0.096879, -0.012625),
    8: (28.3841, -0.046639, -0.026625, 0.047862, -0.058314, 0.032605, -0.0090239, 0.0012872, -8.8186e-05, 2.1386e-06),
    9: (50.563, -0.046338, -0.0063351, 0.0012735, -0.031164, 0.053415, -0.045121, 0.020236, -0.0045246, 0.00039741),
    10: (68.6854, -0.031677, 0.042822, -0.065431, 0.027783, -0.005655, 0.00063943, -4.1282e-05, 1.4285e-06, -2.06e-08),
    11: (-0.1224, -0.046963, 0.065879, -0.073263, 0.037923, -0.010484, 0.0016867, -0.00015926, 8.2079e-06, -1.7843e-07),
    12: (-39.6148, 0.20378, -0.38895, 0.41463, -0.39107, 0.26438, -0.11603, 0.030632, -0.0043498, 0.00025338),
    13: (-23.1823, 0.19121, -0.26153, 0.14831, -0.052227, 0.011813, -0.00167, 0.0001411, -6.4918e-06, 1.2496e-07),
    14: (-11.6756, -0.39612, 0.19227, -0.028603, -0.0054661, 0.0028607, -0.00049061, 4.3207e-05, -1.9581e-06, 3.6189e-08),
    15: (-4.8144, -0.2564, 0.16084, -0.06686, 0.018667, -0.0033742, 0.0003791, -2.5209e-05, 9.025e-07, -1.3357e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.25, None),  # 1
    (1.8774, 0.2476, 1.55),
    (1.8808, 0.1133, None),
    (2.0682, 0.5917, 1.55),
    (-19.1747, 0.03, None),  # 5
    (10.4617, 0.24, 1.67),
    (2.9322, 0.3507, None),
    (7.4076, 0.4366, 1.65),
    (23.198, 0.4072, None),
    (-12.4677, 0.5667, 1.55),  # 10
    (-2.4428, 0.04, None),
    (3.1732, 0.24, 1.65),
    (2.8952, 0.3948, None),
    (1.2534, 0.24, 1.55),
    (0.7744, 0.2633, None),  # 15
    (0.0, 0.2205, 1.52),
    (0.0, 0.6175, None),  # 17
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
