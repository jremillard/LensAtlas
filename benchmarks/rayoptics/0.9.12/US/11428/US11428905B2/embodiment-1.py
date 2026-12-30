"""Miniature camera lens, 7 elements, 6.588 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.091126, 0.0015979, 0.00013054, 0.0020006, -0.0039015, 0.0040569, -0.0024363, 0.00083818, -0.00015364, 1.1141e-05),
    2: (-17.912, -0.0027388, -0.002343, 0.0037188, -0.0047654, 0.0037002, -0.0017971, 0.00051402, -7.9705e-05, 5.077e-06),
    3: (-90.373, -0.015923, 0.0049239, 0.0029017, -0.0019753, 0.00039664, 0.00021798, -0.0001554, 3.9859e-05, -3.4654e-06),
    4: (1.2085, -0.0069431, 0.012788, -0.01556, 0.032236, -0.03736, 0.026055, -0.010719, 0.0023995, -0.00022031),
    5: (-62.25, -0.011612, -0.0014153, 0.0016822, -0.011538, 0.016096, -0.01237, 0.0054208, -0.0012805, 0.00012677),
    6: (35.989, -0.021889, 0.004559, -0.0019263, -0.0076414, 0.0090963, -0.0053248, 0.0016885, -0.00025346, 1.114e-05),
    7: (-13.718, -0.05411, 0.020698, -0.023721, 0.020936, -0.01204, 0.0036918, -0.0003531, -5.7963e-05, 1.0241e-05),
    8: (-5.5231, -0.046195, 0.014078, -0.012279, 0.0082921, -0.0034449, 0.00070446, 1.1885e-05, -2.656e-05, 2.7729e-06),
    9: (29.277, -0.0073796, 0.0045575, -0.011241, 0.010296, -0.0054844, 0.0016837, -0.00030078, 2.9369e-05, -1.21e-06),
    10: (-68.105, -0.025937, -0.0041407, 0.0031229, 0.001702, -0.001775, 0.00056111, -8.5221e-05, 6.3832e-06, -1.8992e-07),
    11: (-16.816, 0.0044384, -0.029032, 0.010871, -0.0010594, -0.00044614, 0.00015566, -2.0394e-05, 1.2562e-06, -3.0311e-08),
    12: (20.627, 0.027636, -0.033075, 0.011155, -0.0019916, 0.00015802, 3.6015e-06, -1.6457e-06, 1.1306e-07, -2.5979e-09),
    13: (-0.59557, -0.0139, -0.0037918, 0.002583, -0.00047826, 4.7206e-05, -2.7926e-06, 9.9702e-08, -1.9903e-09, 1.7126e-11),
    14: (0.0085496, -0.036493, 0.00666, -0.00074998, 5.1869e-05, -2.0838e-06, 2.8492e-08, 1.2544e-09, -5.8198e-11, 7.0171e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.38, 0.865, 1.5444),  # 1
    (7.117, 0.23, None),
    (21.176, 0.373, 1.67),
    (7.979, 0.34, None),
    (21.528, 0.497, 1.5346),  # 5
    (-392.623, 0.272, None),
    (15.962, 0.346, 1.661),
    (14.907, 0.725, None),
    (-48.783, 0.491, 1.5346),
    (-11.244, 0.255, None),  # 10
    (5.325, 0.65, 1.5661),
    (24.164, 0.728, None),
    (-3.353, 0.706, 1.5444),
    (7.097, 0.2, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.593, None),  # 16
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
