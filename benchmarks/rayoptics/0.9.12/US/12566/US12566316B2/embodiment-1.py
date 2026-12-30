"""Miniature camera lens, 6 elements, 2.517 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-34.91, 0.02423, -0.0042837, 0.00054904, -4.4768e-05, 2.0317e-06, -4.0649e-08, 1.2027e-10, 0.0, 0.0),
    2: (10.864, 0.11915, -0.060669, 0.010261, 0.092245, -0.13854, 0.095244, -0.034346, 0.0061707, -0.00043425),
    3: (-3.9315, -0.075366, 0.12288, -1.9013, 12.735, -52.41, 133.04, -201.99, 166.99, -57.656),
    4: (20.876, -0.15958, 0.017996, 0.1986, -0.76537, 1.4962, -1.7025, 1.1335, -0.40364, 0.058749),
    5: (-7.6039, -0.077987, 0.045622, -0.065924, 0.072592, -0.054002, 0.03148, -0.012458, 0.0027604, -0.00025487),
    6: (22.031, -0.40344, 0.87327, -1.1857, 0.97206, -0.49773, 0.15919, -0.03081, 0.0033499, -0.00016233),
    7: (-63.015, -0.40705, 0.602, -0.52879, 0.13584, 0.17427, -0.1899, 0.083408, -0.018259, 0.0016456),
    8: (-24.914, -0.19479, 0.22736, -0.20387, 0.12501, -0.047364, 0.010775, -0.0014206, 9.9586e-05, -2.8695e-06),
    9: (-8.7864, 0.014185, 0.026617, -0.043649, 0.021889, -0.0057216, 0.0008812, -8.0942e-05, 4.1059e-06, -8.838e-08),
    10: (-16.22, -0.022737, 0.089728, -0.08607, 0.03958, -0.010556, 0.00172, -0.00016894, 9.1728e-06, -2.1092e-07),
    11: (-4.0926, -0.18788, 0.032741, 0.034682, -0.027427, 0.0092815, -0.0017338, 0.00018302, -1.0174e-05, 2.3067e-07),
    12: (-1.0759, -0.23198, 0.099308, -0.028808, 0.0055198, -0.00068061, 5.2576e-05, -2.437e-06, 6.1598e-08, -6.5044e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.761, 0.758, 1.5267),  # 1
    (5.729, 1.359, None),
    (14.783, 0.976, 1.5444),
    (-5.603, 0.208, None),
    (3.276, 1.128, 1.5267),  # 5
    (-8.179, 0.04, None),
    (4.673, 0.281, 1.67),
    (2.738, 0.276, None),
    (1.376, 0.585, 1.5346),
    (1.928, 1.07, None),  # 10
    (1.894, 0.467, 1.64),
    (1.48, 0.28, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.62, None),  # 14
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
