"""Miniature camera lens, 5 elements, 5 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.5765, 0.002299, 0.0047846, -0.0078713, -0.0092307, 0.038825, -0.053697, 0.037746, -0.013623, 0.0019971),
    2: (-99.0, -0.017434, 0.036687, -0.064461, 0.094895, -0.12797, 0.13494, -0.097909, 0.042209, -0.0080243),
    3: (93.5608, -0.030356, 0.074809, -0.0832, 0.06258, -0.033985, 0.031984, -0.040705, 0.028401, -0.0077507),
    4: (6.3454, -0.032769, 0.057992, -0.090202, 0.14415, -0.23011, 0.28526, -0.2296, 0.1048, -0.020369),
    5: (81.3754, -0.052249, -0.021828, 0.077423, -0.23772, 0.44408, -0.55051, 0.43293, -0.19574, 0.039139),
    6: (9.0701, -0.043915, -0.019338, 0.04789, -0.096829, 0.12187, -0.098886, 0.049788, -0.014172, 0.0017577),
    7: (-99.0, -0.0057936, -0.0083547, 0.0021691, -0.0029441, 0.0025907, -0.0011898, 0.000288, -3.4648e-05, 1.6408e-06),
    8: (0.0928, 0.0025066, 0.0020162, -0.0066838, 0.004028, -0.0010875, 0.00013669, -3.8635e-06, -7.3288e-07, 5.2639e-08),
    9: (-99.0, -0.17315, 0.059718, -0.0096893, 0.00082414, -2.7963e-05, -1.0294e-06, 1.3561e-07, -4.9218e-09, 6.4379e-11),
    10: (-7.4502, -0.061222, 0.017338, -0.0026787, 0.00022517, -6.4645e-06, -5.4263e-07, 5.8065e-08, -2.0648e-09, 2.6422e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.2315, 0.7727, 1.55),  # 1
    (-375.8174, 0.1016, None),
    (11.8849, 0.2474, 1.67),
    (3.4804, 0.5103, None),
    (-13.4502, 0.5855, 1.57),  # 5
    (-6.978, 0.9288, None),
    (14.607, 0.6253, 1.55),
    (-4.4396, 0.9556, None),
    (3.7394, 0.35, 1.54),
    (1.2655, 0.4056, None),  # 10
    (0.0, 0.2963, 1.52),
    (0.0, 0.3608, None),  # 12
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
