"""Miniature camera lens, 6 elements, 4.127 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.23223, 0.014003, -0.022875, 0.012285, 0.029467, -0.009045, -0.0092448, 0.0042292),
    2: (21.001, -0.13504, 0.11575, -0.023989, -0.0080692, 0.040114, 0.016174, -0.042251),
    3: (21.549, -0.13451, 0.1506, -0.053621, -0.012442, 0.013205, 0.0050007, -0.017891),
    4: (5.6285, -0.06265, 0.1075, -0.031221, 0.0066532, -0.038785, 0.041705, -0.018032),
    5: (0.0, -0.055251, 0.000956, -0.0021387, -0.01821, 0.020992, -0.025451, 0.01418),
    6: (-2.6468, -0.064266, -0.020051, 0.00061693, 0.0029376, -0.01252, 0.0094352, -0.0031995),
    7: (-66.703, -0.12301, 0.071033, -0.013977, -0.00019892, 0.0024556, -0.001272, 0.00018037),
    8: (-2.703, -0.12244, 0.06099, -0.00066817, -0.0020035, -0.0002935, 0.00010694, -1.2333e-05),
    9: (-5.3858, -0.06635, -0.00041417, -0.0017434, -0.0012494, 0.00057214, -0.00019995, 6.8766e-06),
    10: (-1054.4, 0.034116, -0.031844, 0.0090268, -0.0015401, 0.0001807, -1.544e-05, 8.7746e-07),
    11: (-1.6372, 0.02192, -0.015644, 0.0058306, -0.00098863, 8.9921e-05, -4.2179e-06, 7.344e-08),
    12: (176.84, 0.0053036, -0.0082951, 0.0026583, -0.00051078, 5.2741e-05, -2.6714e-06, 5.594e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.874, 0.554, 1.5439),  # 1
    (4.82, 0.102, None),
    (5.096, 0.287, 2.1021),
    (3.666, 0.352, None),
    (-23.404, 0.601, 1.713),  # 5
    (-3.734, 0.362, None),
    (-4.717, 0.159, 1.6355),
    (-9.235, 0.3, None),
    (2.998, 0.564, 1.5352),
    (-97.02, 0.905, None),  # 10
    (-1.399, 0.199, 1.5352),
    (-40.668, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.139, None),  # 14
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
