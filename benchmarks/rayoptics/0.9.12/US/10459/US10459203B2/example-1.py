"""Miniature camera lens, 7 elements, 4.324 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.1231672, -0.01043782, 0.01454843, -0.04494287, 0.04772592, -0.02993043, 0.00787013, -0.0001321696, -0.000190762),
    2: (-31.7396, -0.01506912, 0.007809646, -0.1042633, 0.1485996, -0.1039013, 0.04134505, -0.009179936, 0.000896087),
    3: (-17.16735, -0.07516615, 0.1824547, -0.4467193, 0.6245437, -0.5041557, 0.2490018, -0.07158608, 0.009121201),
    4: (-4.667281, -0.1008802, 0.2597958, -0.5472707, 0.7776596, -0.7131521, 0.4243436, -0.1474167, 0.021898576),
    5: (1.100744, -0.08314364, 0.1105371, -0.2671414, 0.447878, -0.5195353, 0.3842711, -0.1518532, 0.024321547),
    6: (-52.33252, -0.01726335, -0.02026445, 0.03204298, -0.07866939, 0.0939272, -0.0622205, 0.02696224, -0.005216322),
    7: (88.94623, -0.09480821, 0.07755493, -0.1297176, 0.02115491, 0.09799022, -0.09109947, 0.04206995, -0.009303427),
    8: (23.11317, -0.1127543, 0.2534261, -0.4404771, 0.5014547, -0.4656573, 0.3332648, -0.1391162, 0.024306268),
    9: (-7.085514, -0.0846284, 0.2706194, -0.3883292, 0.3151669, -0.1855522, 0.07823532, -0.02036898, 0.002339832),
    10: (0.0, -0.3017455, 0.5029504, -0.6020604, 0.4810302, -0.2579051, 0.08706344, -0.01625206, 0.001251491),
    11: (-9.867405, -0.08419646, 0.1265684, -0.1708888, 0.1068173, -0.03448127, 0.003473622, 0.0007623498, -0.00015161),
    12: (-10.61683, -0.01073654, 0.02041566, -0.04562344, 0.03094665, -0.01146995, 0.002460459, -0.0002829771, 1.3406e-05),
    13: (-0.4292304, -0.3142721, 0.178786, -0.08259206, 0.02818674, -0.00628696, 0.0008512923, -6.356961e-05, 2.01e-06),
    14: (-0.7934549, -0.2214913, 0.1059749, -0.04191293, 0.01119773, -0.001882349, 0.0001899364, -1.051123e-05, 2.45e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0001, 0.705, 1.544),  # 1
    (5.6139, 0.1043, None),
    (3.5798, 0.16, 1.661),
    (2.2313, 0.1365, None),
    (2.6114, 0.44, 1.544),  # 5
    (8.6117, 0.3985, None),
    (-11.9886, 0.22, 1.544),
    (-6.7243, 0.26, None),
    (-3.3038, 0.35, 1.661),
    (173.4015, 0.03, None),  # 10
    (2.0268, 0.54, 1.661),
    (3.1666, 0.262, None),
    (2.2206, 0.7422, 1.544),
    (1.6692, 0.6315, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.2435, None),  # 16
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
