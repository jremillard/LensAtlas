"""Miniature camera lens, 4 elements, 1.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-17.9615, 0.030642, -0.0072951, 0.0012109, -0.00012987, 8.262e-06, -2.7182e-07, 3.1667e-09),
    2: (6.3792, 0.11256, -0.074553, 0.11962, -0.11722, 0.064425, -0.017817, 0.0018859),
    4: (-6.9733, -0.096298, 0.32387, -1.1075, 2.0286, -2.1221, 1.1737, -0.26935),
    5: (26.9277, -0.14363, 0.11071, -0.11036, 0.077104, -0.034727, 0.008777, -0.00096168),
    6: (-6.612, 0.008599, -0.00070148, -0.0011257, 0.00052453, -0.00011488, 1.3396e-05, -6.6236e-07),
    7: (-7.9763, 0.0086813, -0.0032359, -0.0025427, 0.0012039, -0.00022194, 2.0108e-05, -7.5337e-07),
    8: (-1.1513, -0.0074705, -0.0041334, -0.00066334, -1.719e-05, -3.676e-06, 2.0842e-05, -3.023e-06),
    9: (-4.4913, -0.015401, 0.013561, -0.0080973, 0.0024632, -0.00028327, 1.6408e-05, -2.8404e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.3375, 0.65, 1.53),  # 1
    (6.6251, 1.2212, None),
    (0.0, 0.1525, None),
    (-17.5295, 1.3747, 1.53),
    (-9.6204, 0.3287, None),  # 5
    (1.9273, 2.5097, 1.53),
    (-2.7849, 0.03, None),
    (3.4511, 1.2218, 1.62),
    (1.8713, 0.9759, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.2446, None),  # 11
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
