"""Miniature camera lens, 6 elements, 6.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.009403, -0.015071, 0.018818, -0.011005, 0.0023323, 0.00077412, -0.0004414, 3.5936e-05, 4.6517e-06),
    2: (0.0, 0.0013573, -0.078119, 0.18791, -0.24438, 0.20708, -0.117, 0.042931, -0.0092598, 0.00087933),
    3: (0.0167, 0.010786, -0.062882, 0.16317, -0.22551, 0.19915, -0.11747, 0.044764, -0.0098252, 0.00091017),
    4: (-99.0, -0.034332, 0.044079, -0.0030053, -0.06398, 0.069775, -0.026114, -0.00071114, 0.0026219, -0.00044993),
    5: (35.1386, -0.033976, 0.050165, 0.08945, -0.29579, 0.35696, -0.22025, 0.06877, -0.0086182, 0.0),
    6: (3.3993, -0.023344, 0.092273, -0.28524, 1.0105, -2.2339, 2.959, -2.284, 0.94906, -0.16437),
    8: (88.735, -0.095738, 0.07138, -0.1914, 0.75794, -1.666, 2.2219, -1.7596, 0.75966, -0.13784),
    9: (97.4196, -0.093307, 0.04761, -0.03404, 0.093504, -0.13162, 0.11707, -0.058861, 0.013741, -0.00090524),
    10: (43.3904, -0.018019, -0.072914, 0.087173, -0.091996, 0.067592, -0.034395, 0.010662, -0.0017224, 0.00010929),
    11: (0.0, -0.0010473, -0.069157, 0.073436, -0.05722, 0.030449, -0.011074, 0.0024941, -0.00030258, 1.4944e-05),
    12: (23.944, -0.22409, 0.095105, -0.017741, -0.00087567, 0.00057216, 1.2151e-05, -1.7586e-05, 1.8685e-06, -6.1232e-08),
    13: (-14.1796, -0.13687, 0.067035, -0.02062, 0.0039112, -0.00046689, 3.2255e-05, -1.0963e-06, 9.4727e-09, 2.1247e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8397, 0.3428, 1.55),  # 1
    (3.9176, 0.12, None),
    (2.4518, 0.8387, 1.55),
    (-200.0, 0.0853, None),
    (13.2789, 0.342, 1.67),  # 5
    (3.2794, 0.2854, None),
    (0.0, 0.4024, None),
    (13.5935, 0.2375, 1.55),
    (12.4699, 0.9967, None),
    (-10.666, 0.5182, 1.67),  # 10
    (-4.8688, 0.495, None),
    (11.0298, 0.3, 1.55),
    (2.3399, 1.0224, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
