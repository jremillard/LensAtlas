"""Miniature camera lens, 6 elements, 4.156 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.60114, -0.00039356, -0.0049148, -0.035656, -0.0034599, 0.010045, 0.026539, -0.030189),
    2: (-3.9971, -0.14306, 0.11188, -0.028302, -0.0324, 0.014748, 0.011616, -0.025867),
    3: (14.931, -0.15558, 0.18201, -0.046788, -0.014229, 0.0090666, 0.00018953, -0.022101),
    4: (4.8184, -0.044092, 0.082658, -0.044055, 0.011409, -0.021238, 0.049258, -0.044481),
    5: (0.0, -0.046689, -0.011401, -0.01367, -0.020761, 0.022927, -0.025157, 0.015153),
    6: (-7.7064, -0.065031, -0.028997, 0.0025247, 0.0050226, -0.013062, 0.0083634, -0.0021669),
    7: (-48.038, -0.12894, 0.073348, -0.012341, -0.00010266, 0.0022515, -0.0013468, 0.00021811),
    8: (-110.95, -0.11902, 0.059635, -0.0017318, -0.0021627, -0.00024497, 0.00013981, -7.9994e-06),
    9: (-7.0832, -0.055961, 0.004033, -0.0019698, -0.001171, 0.00068159, -0.00016988, 9.0801e-06),
    10: (0.0, 0.040396, -0.031741, 0.0089631, -0.0015649, 0.00017645, -1.5655e-05, 9.8289e-07),
    11: (-1.3667, 0.0218, -0.015305, 0.0058781, -0.00098388, 9.0164e-05, -4.2491e-06, 4.8983e-08),
    12: (-72.702, 0.0051283, -0.0081532, 0.0026966, -0.00050767, 5.2827e-05, -2.6902e-06, 5.1924e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.878, 0.423, 1.5439),  # 1
    (5.234, 0.049, None),
    (4.685, 0.224, 1.6448),
    (2.736, 0.424, None),
    (15.467, 0.655, 1.713),  # 5
    (-4.438, 0.342, None),
    (-4.252, 0.301, 1.902),
    (-12.256, 0.282, None),
    (2.657, 0.57, 1.5352),
    (-37.855, 0.965, None),  # 10
    (-1.412, 0.237, 1.5352),
    (-20.943, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 14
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
