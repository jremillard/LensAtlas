"""Camera lens, 8 elements, 7.956 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (8.2388, -0.00047605, -1.5285e-05, 6.7999e-07, -6.7779e-08, 2.05e-09, -3.5635e-11, 3.4356e-13, -1.3188e-15, -2.2252e-15),
    7: (-0.15012, 3.0849e-05, -2.9007e-06, 3.7222e-07, -2.3188e-08, 1.0089e-09, -4.1172e-12, -4.4906e-13, -1.7248e-14, 9.701e-16),
    12: (18.275, 9.3322e-05, 1.3877e-05, -5.9836e-08, 3.1466e-11, -2.1374e-10, 2.2834e-12, 7.0198e-14, -1.1661e-15, -8.0521e-17),
    13: (-90.0, 0.00046139, 1.6877e-05, 1.3448e-07, -3.5222e-09, 1.054e-10, -4.7993e-12, -6.0343e-14, 4.8322e-15, -6.965e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -12.898, None),  # 1
    (66.981, 1.3, 1.5891),
    (6.97, 3.14, None),
    (10.852, 1.315, 1.7552),
    (12.189, 6.754, None),  # 5
    (14.845, 5.141, 1.6192),
    (-13.07, 0.2, None),
    (17.41, 4.928, 1.497),
    (-8.378, 0.05, None),
    (-10.583, 0.25, 1.7618),  # 10
    (31.535, 1.441, None),
    (25.66, 0.8, 1.8513),
    (68311.732, 1.686, None),
    (31.282, 5.372, 1.734),
    (109.687, 1.541, None),  # 15
    (-10.854, 0.5, 1.8052),
    (-281.556, 0.199, None),
    (0.0, 0.9, 1.5168),
    (0.0, 0.199, None),  # 19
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
