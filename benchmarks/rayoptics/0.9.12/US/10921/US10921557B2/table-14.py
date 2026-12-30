"""Miniature camera lens, 4 elements, 4.256 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3259, 0.018752, -0.05104, 0.12377, -0.13354, 0.056256, 0.011079, -0.01186),
    2: (6.7683, -0.0014825, 0.00044649, 0.011817, -0.033963, 0.037787, -0.028131, 0.006775),
    3: (2.5172, 0.065526, -0.29416, 1.7133, -2.6488, -2.1044, 11.07, -8.9033),
    4: (2.8462, -0.028042, 0.49982, -2.0348, 5.1222, 2.1632, -27.349, 32.299),
    5: (25.0132, -0.27561, -1.073, 7.1781, -30.89, 77.208, -103.38, 54.734),
    6: (50.0, -0.26455, 0.43708, -1.8219, 5.3347, -8.3698, 6.6714, -2.175),
    7: (50.0, -0.40948, 0.7379, -1.1939, 1.2722, -0.76319, 0.23757, -0.030083),
    8: (-99.99, -0.22991, 0.21209, -0.19481, 0.089887, -0.0099298, -0.0052622, 0.0012885),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2778, 0.7436, 1.528),  # 1
    (4.2149, 0.5099, None),
    (2.4455, 0.25, 1.528),
    (2.0473, 0.3953, None),
    (-7.2354, 0.243, 1.622),  # 5
    (38.752, 0.6982, None),
    (-32.1547, 0.37, 1.528),
    (3.8425, 0.053, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.5, None),  # 10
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
