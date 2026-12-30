"""Miniature camera lens, 6 elements, 3.403 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2223, -0.023, 0.1781, -0.8871, 2.8078, -5.3162, 5.3355, -2.1958, -0.213, 0.0824),
    2: (31.8498, -0.0856, 0.0788, 0.2822, -2.0212, 5.0262, -9.463, 7.6451, -1.3173, 0.0254),
    3: (68.5364, -0.1574, 0.368, -0.3724, -0.7024, 2.097, -4.2193, 1.0389, 2.3565, 0.2378),
    4: (11.8998, -0.1788, 0.0781, 1.8293, -8.4622, 16.4637, -16.6546, 6.1504, 1.0115, -0.5126),
    5: (-39.3252, -0.0757, -0.072, -0.6762, 5.3632, -22.7981, 52.371, -62.2364, 30.0835, -0.8706),
    6: (100.002, -0.0663, 0.1602, -1.775, 5.4357, -10.1877, 11.9012, -8.7621, 3.5906, -0.3485),
    7: (0.9789, -0.0795, 0.1241, 0.028, -0.0468, -0.0925, -0.0114, 0.1104, 0.1352, -0.139),
    8: (7.1795, -0.1181, 0.1075, -0.2241, 0.5034, -0.3349, 0.0276, 0.0364, -0.0083, 0.0015),
    9: (23.9027, 0.0125, 0.0612, 0.028, -0.6817, 1.2093, -1.0751, 0.527, -0.1369, 0.0154),
    10: (-11.1021, -0.1673, 0.8151, -1.2802, 1.1339, -0.6747, 0.2568, -0.0539, 0.0046, 2.27e-05),
    11: (1.0389, -0.0982, 0.0327, -0.0013, 0.0009, -0.0008, 0.0002, -1.5e-05, -7.7e-08, 4.31e-08),
    12: (-8.9813, -0.0965, 0.042, -0.0197, 0.0082, -0.0021, 0.0003, -1.6e-05, -5.6e-08, 2.8e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4660567, 0.476234, 1.5445),  # 1
    (5.5950548, 0.081116, None),
    (7.1304251, 0.193175, 1.6613),
    (3.1365222, 0.158709, None),
    (5.2645592, 0.415561, 1.5445),  # 5
    (-14.651956, 0.151137, None),
    (-1.8604671, 0.301127, 1.6613),
    (-3.5435494, 0.178118, None),
    (8.9927298, 0.553259, 1.5445),
    (-1.2699443, 0.163208, None),  # 10
    (-6.3416875, 0.628035, 1.5348),
    (1.2990588, 0.399996, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.524587, None),  # 14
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
