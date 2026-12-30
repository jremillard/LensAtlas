"""Miniature camera lens, 7 elements, 4.56 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0431, -0.00687, 0.000336, -0.01153, 0.012669, -0.01096, 0.006231, -0.0026, 0.000684, -7.7e-05),
    2: (5.3344, 0.005795, -0.04367, 0.024641, -0.03471, 0.035528, -0.0136, -0.00027, 0.001394, -0.00025),
    3: (-84.4626, -0.01139, -0.02802, 0.034211, -0.05117, 0.067762, -0.04805, 0.01794, -0.00332, 0.000243),
    4: (-18.5399, -0.0279, -0.00375, 0.040157, -0.10326, 0.18938, -0.20285, 0.12383, -0.04073, 0.00573),
    6: (-1.2239, -0.04697, -0.00607, 0.016768, -0.08812, 0.17587, -0.19387, 0.12579, -0.04436, 0.006707),
    7: (-23.9809, -0.02981, -0.05243, 0.1402, -0.46, 0.86196, -0.94164, 0.6056, -0.21291, 0.031672),
    8: (7.6419, -0.02879, -0.18866, 0.50135, -0.61953, 0.35927, 0.10485, -0.29494, 0.16237, -0.03046),
    9: (36.9566, 0.040967, -0.4363, 1.1, -1.6356, 1.6619, -1.0938, 0.43444, -0.09409, 0.008515),
    10: (5.4515, 0.082698, -0.34261, 0.58739, -0.68061, 0.51102, -0.22987, 0.050214, -0.00056, -0.00124),
    11: (-99.0, 0.045791, -0.05082, 0.023003, -0.00522, -0.00026, 0.000573, -0.00017, 2.25e-05, -1.2e-06),
    12: (-99.0, -0.05092, 0.05445, -0.11251, 0.10679, -0.05637, 0.017785, -0.00331, 0.000334, -1.4e-05),
    13: (-7.1246, 0.038418, 0.046604, -0.14856, 0.11897, -0.0483, 0.011247, -0.00152, 0.00011, -3.3e-06),
    14: (-0.0362, 0.050084, 0.076963, -0.23414, 0.20178, -0.08863, 0.022431, -0.00331, 0.000266, -9e-06),
    15: (-40.7227, 0.042057, -0.08275, 0.046486, -0.0133, 0.001767, 1.35e-05, -3.7e-05, 4.55e-06, -1.8e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9896, 0.7196, 1.55),  # 1
    (5.8505, 0.1027, None),
    (10.8692, 0.2, 1.67),
    (3.8866, 0.1231, None),
    (0.0, 0.1395, None),  # 5
    (2.4129, 0.4815, 1.55),
    (10.4128, 0.4881, None),
    (-5.2095, 0.2, 1.65),
    (-10.6063, 0.1333, None),
    (8.5102, 0.58, 1.55),  # 10
    (65.9739, 0.3264, None),
    (39.2931, 0.6345, 1.65),
    (-4.4366, 0.2311, None),
    (-2.8646, 0.2, 1.54),
    (3.4241, 0.8, None),  # 15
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
