"""Miniature camera lens, 6 elements, 3.157 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.094053, -0.075701, 0.082162, -0.15364, 0.0034827, 0.1246, 0.14337, -0.25962),
    2: (8.6617, 0.027998, 0.045593, -0.29339, -0.087697, 0.37894, 0.38493, -0.8483),
    3: (1.7614, 0.08792, -0.026467, -0.24837, -0.10014, 0.19639, 0.25502, -0.75118),
    4: (0.0, -0.12761, 0.00052712, -0.16075, 0.035994, 0.055004, -0.16966, 0.10669),
    5: (-5.4041, -0.11861, -0.076983, -0.10411, 0.048263, 0.19493, 0.20662, -0.2151),
    6: (3.009, -0.046857, -0.10723, 0.0098084, 0.081816, -3.7375e-05, -0.028067, 0.029431),
    7: (0.0, -0.14544, 0.051213, 0.035587, -0.023858, -0.0073209, 0.080075, -0.076615),
    8: (1.3819, -0.1292, 0.054634, 0.029834, 0.010435, 0.011474, 0.0059614, 0.00068998),
    9: (-5.8525, -0.024932, -0.0054171, 0.0043528, -0.0006193, -0.0041433, -0.0018204, -0.00012617),
    10: (-4.8966, 0.039983, -0.01838, -0.0014213, 0.00025802, 0.00021082, 8.7107e-05, -1.1756e-05),
    11: (-7.2345, -0.074583, 0.011057, 0.00013011, -4.4009e-05, -5.0722e-06, -2.0335e-06, 3.21e-07),
    12: (-4.3613, -0.040088, 0.0069169, -0.00095203, 5.3151e-05, -4.6273e-07, -7.3212e-08, 6.294e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.126, 0.22, 1.5445),  # 1
    (4.546, 0.035, None),
    (2.662, 0.4, 1.5445),
    (13.421, 0.175, None),
    (2.995, 0.23, 1.6613),  # 5
    (2.992, 0.331, None),
    (-4.129, 0.434, 1.5352),
    (-1.851, 0.196, None),
    (-0.761, 0.296, 1.6713),
    (-1.22, 0.039, None),  # 10
    (1.025, 0.888, 1.5352),
    (1.116, 0.943, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
