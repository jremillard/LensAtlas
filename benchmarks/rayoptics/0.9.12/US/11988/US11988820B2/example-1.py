"""Miniature camera lens, 6 elements, 5.53 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.02771393, 0.1502619, -0.4384612, 0.7711761, -0.8467353, 0.5839715, -0.2458119, 0.05768004, -0.005787118),
    3: (0.0, -0.05056457, -0.04044067, 0.2434118, -0.4750834, 0.5510819, -0.3986964, 0.174328, -0.04177795, 0.004157832),
    4: (0.0, -0.08851514, 0.06581313, 0.03060641, -0.1227748, 0.1639568, -0.1290245, 0.06001583, -0.01463737, 0.001353068),
    5: (0.0, -0.03077377, 0.03498363, -0.06764146, 0.3898884, -0.9066317, 1.10443, -0.7528307, 0.2732169, -0.04113839),
    6: (0.0, -0.011628, -0.2015362, 0.5729473, -0.9047213, 0.7771034, -0.3042757, -0.01535008, 0.05143853, -0.01166809),
    7: (0.0, -0.0778228, 0.1743497, -0.5328618, 0.9684411, -1.093582, 0.7694781, -0.3280782, 0.07750353, -0.007745891),
    8: (0.0, -0.03348945, -0.06170453, 0.09977197, -0.08488299, 0.0414086, -0.01122189, 0.001282026, 4.389803e-05, -1.54518e-05),
    9: (0.0, -0.02010188, -0.057859, 0.06757016, -0.04637565, 0.02056486, -0.005900684, 0.001048704, -0.000103835, 4.343394e-06),
    10: (0.0, 0.02949289, -0.03550467, 0.01275912, -0.003823184, 0.001091314, -0.0002119399, 2.393337e-05, -1.426969e-06, 3.489397e-08),
    11: (-6.223146, -0.0166563, 0.0153522, -0.01379924, 0.005907609, -0.001313769, 0.0001652649, -1.187952e-05, 4.541921e-07, -7.138855e-09),
    12: (4.931887, -0.05589169, 0.01121211, -0.0006387267, 1.357945e-05, -8.673908e-06, 1.680153e-06, -1.312775e-07, 4.812865e-09, -6.916367e-11),
    13: (-7.687491, -0.04723849, 0.01475135, -0.003368824, 0.0005309471, -5.816102e-05, 4.320403e-06, -2.055932e-07, 5.618302e-09, -6.671705e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.54, None),  # 1
    (2.0282, 0.7734, 1.544),
    (5.4468, 0.0863, None),
    (6.2765, 0.29, 1.671),
    (4.1752, 0.4318, None),  # 5
    (15.5621, 0.4167, 1.535),
    (25.0346, 0.482, None),
    (5.8322, 0.4, 1.639),
    (5.2173, 0.3961, None),
    (-20.5823, 0.952, 1.535),  # 10
    (-1.7211, 0.3683, None),
    (-10.5423, 0.5221, 1.535),
    (1.7098, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.6712, None),  # 15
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
