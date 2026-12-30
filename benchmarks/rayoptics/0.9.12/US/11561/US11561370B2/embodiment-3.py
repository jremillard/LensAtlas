"""Miniature camera lens, 4 elements, 2.24 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.15861, 0.348647, 1.11979, -10.643, 37.8249, -56.8448, 7.34951),
    3: (-11.2053, -0.1963, -0.16496, -4.26903, 10.6562, -25.796, 14.2097),
    4: (22.0287, -0.605471, -0.693379, -1.19606, -9.87553, 48.3148, -18.4982),
    5: (10.5054, -0.178057, -0.908795, 2.74587, -8.91092, 19.6838, -11.4719),
    6: (-22.0688, 0.139338, -0.112771, 0.927513, -3.53807, 5.77991, -3.58607),
    7: (-0.838824, 0.556899, -0.786932, 1.77561, 0.0482282, -2.30401, 1.20945),
    8: (3.74912, -0.577876, 0.691069, -0.572752, 0.369613, -0.147509, 0.0244073),
    9: (-5.16702, -0.333222, 0.362537, -0.283508, 0.133009, -0.0340362, 0.00358926),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.146370443, None),  # 1
    (1.04389493888, 0.418022841, 1.5445),
    (4.10074677056, 0.23534438, None),
    (-2.95151209224, 0.277674914, 1.6613),
    (-26.1365401952, 0.190497209, None),  # 5
    (-3.00680503161, 0.445410079, 1.5445),
    (-0.686000561359, 0.270250457, None),
    (4.81815485095, 0.30232429, 1.5445),
    (0.733241118107, 0.488520207, None),
    (0.0, 0.21, 1.518),  # 10
    (0.0, 0.12028083, None),  # 11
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
