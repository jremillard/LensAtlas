"""Wide-angle lens, 5 elements, 2.71 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2509834, -0.2786727, 0.8961541, -2.321756, 4.158331, -4.801424, 3.458351, -1.407159, 0.2453139),
    2: (0.0, 0.5045987, -1.104773, 12.44789, -77.93297, 304.0985, -727.2931, 1062.919, -864.7498, 299.9766),
    4: (0.0, 0.07231745, -1.467664, 16.44351, -115.5116, 499.4146, -1355.261, 2244.113, -2073.013, 819.2444),
    5: (3.25795, -0.01503137, -0.3905839, 2.382622, -12.26845, 37.64756, -70.4888, 78.98768, -48.41743, 12.52079),
    6: (0.0, -0.1961195, 0.1693132, -1.159287, 3.666129, -7.740929, 10.58094, -9.030675, 4.460636, -0.96026),
    7: (0.0, -0.1491307, 0.2209796, -0.6277157, 1.387827, -2.1993, 2.357787, -1.605569, 0.6126507, -0.101801),
    8: (0.0, 0.04888412, 0.004691617, -0.06143961, 0.2155837, -0.3075183, 0.2765436, -0.1547868, 0.03912541, 0.0),
    9: (-4.767275, -0.1193719, 0.01429285, 0.04777043, -0.1103624, 0.1722451, -0.1423056, 0.07058545, -0.01764496, 0.002097791),
    10: (0.0, 0.08723967, -0.2629688, 0.1818238, 0.009752575, -0.1702128, 0.1716893, -0.08698844, 0.02222286, -0.002324314),
    11: (0.0, 0.131321, -0.4401547, 0.4261467, -0.2472234, 0.08565372, -0.01808581, 0.002418369, -0.0001886686, 0.0),
    12: (0.0, -0.1888548, -0.1579355, 0.1617216, -0.08411183, 0.02434023, -0.003810019, 0.0005227712, -8.456335e-05, 0.0),
    13: (-2.542248, -0.1585787, 0.07628326, -0.02508817, 0.005047677, -0.000528119, 6.847121e-06, 4.56515e-06, -4.582229e-07, 1.441375e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.6422, 0.3742, 1.535),  # 1
    (2.3547, 0.3991, None),
    (0.0, 0.01, None),
    (6.7524, 0.6815, 1.544),
    (-1.906, 0.0217, None),  # 5
    (-500.0, 0.2, 1.671),
    (4.6984, 0.1184, None),
    (-10.3482, 0.7679, 1.535),
    (-1.5848, 0.5045, None),
    (0.0, 0.6953, 1.535),  # 10
    (0.0, 0.1782, None),
    (1.7971, 0.6644, 1.614),
    (1.0555, 0.55, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3008, None),  # 15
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
