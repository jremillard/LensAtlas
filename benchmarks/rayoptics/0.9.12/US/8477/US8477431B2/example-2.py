"""Miniature camera lens, 6 elements, 3.82 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.7895, 0.18079, -0.245193, 0.27098, -0.310815, 0.0472163, -0.0285768),
    3: (-1.0, -0.041352, -0.0222245, -0.172, 0.257721, -0.562962, 0.320589),
    4: (-19.145, -0.0524012, -0.0400804, 0.198912, -1.01823, 1.41611, -0.699005),
    5: (-1.0, -0.125197, -0.0755759, 0.109887, -0.466722, 0.454599, -0.114125),
    6: (-1.0, -0.236532, -0.102026, 0.260277, -0.504569, 0.350965, 0.0),
    7: (47.8716, -0.115265, -0.0304082, 0.116782, -0.0760588, 0.0128235, 0.0),
    8: (-9.30822, -0.0506414, 0.0441101, -0.203744, 0.287196, -0.188618, 0.043497),
    9: (0.479334, -0.0534204, 0.014091, -0.00178118, -0.00428535, 0.0, 0.0),
    10: (0.175671, 0.0533576, 0.00918402, 0.00317603, 0.00317178, 0.0, 0.0),
    11: (-3.43112, -0.110781, 0.154508, -0.136553, 0.0692631, -0.0146475, 0.00072796),
    12: (-1.0, -0.0662049, -0.0240437, 0.0109879, -0.00113304, -0.000184267, 2.71214e-05),
    13: (-5.49365, -0.0689844, 0.0229949, -0.00750639, 0.00160015, -0.000206956, 1.19296e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.09, None),  # 1
    (2.01804, 0.417, 1.514),
    (-18.0116, 0.119, None),
    (-28.1729, 0.339, 1.583),
    (-17.3652, 0.231, None),  # 5
    (-3.4201, 0.306, 1.634),
    (8.1667, 0.15, None),
    (11.9174, 0.796, 1.544),
    (-2.33, 0.18, None),
    (-1.62878, 0.47, 1.544),  # 10
    (-0.97889, 0.391, None),
    (-29.4963, 0.577, 1.544),
    (1.18156, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.282, None),  # 15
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
