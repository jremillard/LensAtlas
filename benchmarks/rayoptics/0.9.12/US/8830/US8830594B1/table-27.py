"""Miniature camera lens, 6 elements, 3.02 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.77372, -0.01771, -0.10778, 0.63436, -2.0914, 3.1494, -2.0293, 0.0),
    3: (-6.7202, -0.20911, 0.091587, 0.042868, -0.59932, 0.41686, -0.19151, 0.0),
    4: (-1.7943, -0.31723, -0.16399, 0.9642, -3.2985, 5.0837, -3.5278, 0.0),
    5: (-4.4472, -0.10267, -0.21264, 0.50269, -0.75207, 0.64664, -0.38591, 0.0),
    6: (-49.948, -0.087327, 0.2963, -0.9281, 1.371, -1.0317, 0.23191, 0.0),
    7: (-1.5694, -0.19293, 0.15406, 0.095388, -0.37655, 0.22853, -0.016526, 0.0),
    8: (-1.3634, 0.0070197, 0.29175, -0.047602, -0.39422, 0.45394, -0.15552, 0.0),
    9: (-1.3716, -0.15602, 0.46782, -0.55502, 0.43054, -0.16885, 0.024655, 0.0),
    10: (-20.027, 0.074738, -0.051211, 0.0070663, -9.5526e-05, 0.0, 0.0, 0.0),
    11: (-0.27487, 0.21626, -0.11348, 0.024288, -0.0019282, 0.0, 0.0, 0.0),
    12: (-4.5366, -0.20343, 0.097069, -0.046786, 0.0191, -0.0045274, 0.00054419, -2.6084e-05),
    13: (-3.2079, -0.15405, 0.081502, -0.034258, 0.0097031, -0.0017024, 0.00016589, -6.8273e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.104, None),  # 1
    (2.032, 0.386, 1.544),
    (3.846, 0.134, None),
    (1.875, 0.24, 1.64),
    (1.834, 0.234, None),  # 5
    (16.285, 0.552, 1.544),
    (-2.261, 0.245, None),
    (-0.7, 0.29, 1.64),
    (-1.317, 0.025, None),
    (2.758, 0.543, 1.544),  # 10
    (-3.791, 0.047, None),
    (1.208, 0.494, 1.544),
    (0.848, 0.65, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.486, None),  # 15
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
