"""Miniature camera lens, 7 elements, 3.42 mm, f/1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.049437, -0.025361, 0.031953, -0.029345, 0.018348, -0.0076283, 0.0020022, -0.00029963, 1.9291e-05),
    2: (0.0, 0.066257, -0.034222, 0.13342, -0.26552, 0.32257, -0.24203, 0.10947, -0.027258, 0.002844),
    3: (0.0, -0.050014, 0.061939, -0.054481, -0.024906, 0.13322, -0.1661, 0.10487, -0.034223, 0.0045775),
    4: (0.0, -0.094986, 0.048499, -0.16529, 0.49625, -0.88289, 0.88719, -0.46643, 0.10077, 0.0),
    6: (0.0, -0.035389, 0.023351, -0.16891, 0.43114, -0.72974, 0.7844, -0.50745, 0.17914, -0.025671),
    7: (0.0, -0.017734, -0.13248, 0.45627, -1.1188, 1.7023, -1.6274, 0.95628, -0.31633, 0.045261),
    8: (0.0, -0.16814, 0.16431, -0.41049, 1.1343, -2.0018, 2.2551, -1.5412, 0.57268, -0.088143),
    9: (0.0, 0.077506, -0.74298, 1.4486, -1.7669, 1.552, -0.95291, 0.3827, -0.090899, 0.0098355),
    10: (0.0, 0.35609, -0.90127, 1.3553, -1.4567, 1.125, -0.6119, 0.22141, -0.047592, 0.004569),
    11: (0.0, 0.054781, 0.0070649, 0.016668, -0.14803, 0.19977, -0.13174, 0.048099, -0.0092557, 0.00073063),
    12: (-1.0, -0.029397, -0.09657, 0.055652, 0.0033622, -0.02677, 0.016779, -0.0048682, 0.00070112, -4.0485e-05),
    13: (-1.0, 0.033591, -0.16791, 0.14483, -0.078246, 0.026621, -0.005526, 0.00067178, -4.3535e-05, 1.1475e-06),
    14: (-1.0, -0.28874, 0.10164, -0.033607, 0.014495, -0.0045774, 0.00086564, -9.5235e-05, 5.6802e-06, -1.4275e-07),
    15: (-1.0, -0.34264, 0.19791, -0.094849, 0.03305, -0.00767, 0.0011355, -0.00010249, 5.1295e-06, -1.0898e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.0673, 0.4917, 1.68),  # 1
    (-12.7732, 0.03, None),
    (1.8369, 0.5841, 1.55),
    (2.3431, 0.1983, None),
    (0.0, 0.0717, None),  # 5
    (4.4575, 0.6325, 1.55),
    (-5.7431, 0.5688, None),
    (-2.0254, 0.2268, 1.68),
    (-4.0576, 0.0312, None),
    (-9.0505, 0.5556, 1.55),  # 10
    (-2.5174, 0.03, None),
    (1.9835, 0.3887, 1.67),
    (2.3591, 0.4513, None),
    (2.1174, 0.3385, 1.54),
    (1.2033, 0.6668, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.1242, None),  # 17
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
