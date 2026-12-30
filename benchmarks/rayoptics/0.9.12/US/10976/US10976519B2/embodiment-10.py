"""Miniature camera lens, 7 elements, 3.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-8.8807, 0.086935, -0.09838, 0.045177, -0.010807, 0.0014817, -0.00012059, 5.7401e-06, -1.4688e-07, 1.5501e-09),
    3: (-7.8649, 0.017746, -0.084082, -0.0063983, 0.10307, -0.081964, 0.029594, -0.0056358, 0.00054967, -2.1654e-05),
    4: (-4.6212, 0.018309, 0.0055991, -0.11457, 0.20171, -0.1436, 0.052169, -0.010271, 0.0010463, -4.3312e-05),
    5: (98.516, 0.089517, -0.17614, 0.12395, -0.04094, 0.0040392, 0.0013777, -0.00048571, 5.8427e-05, -2.5608e-06),
    6: (53.6824, 0.03397, -0.11597, 0.086787, -0.031478, 0.0066343, -0.00085712, 6.7138e-05, -2.9336e-06, 5.4932e-08),
    7: (-11.108, 0.028942, 0.026144, -0.11536, 0.32536, -0.53698, 0.5357, -0.31219, 0.098049, -0.012757),
    8: (30.4255, -0.050756, -0.024355, 0.048643, -0.058499, 0.031444, -0.0082362, 0.0010779, -6.2671e-05, 9.4821e-07),
    9: (-79.1375, -0.04801, -0.018409, 0.032692, -0.075843, 0.094094, -0.069564, 0.02945, -0.0064553, 0.00056657),
    10: (50.5663, 0.016411, -0.0022462, -0.01973, 0.008039, -0.0013967, 0.00013081, -6.9097e-06, 1.9435e-07, -2.2686e-09),
    11: (-0.227, -0.093351, 0.18324, -0.21227, 0.14141, -0.055732, 0.013336, -0.0018987, 0.00014762, -4.8161e-06),
    12: (-21.0755, 0.10367, -0.20302, 0.14738, -0.10652, 0.058248, -0.019915, 0.0039445, -0.00041239, 1.7577e-05),
    13: (-19.0058, 0.12542, -0.192, 0.1023, -0.033192, 0.0072886, -0.0010671, 9.7406e-05, -4.9406e-06, 1.0566e-07),
    14: (-15.6688, -0.40421, 0.19956, -0.033255, -0.0054559, 0.0035807, -0.00072018, 7.4329e-05, -3.945e-06, 8.5153e-08),
    15: (-6.0412, -0.22689, 0.12233, -0.040858, 0.0088829, -0.0012644, 0.00011201, -5.8498e-06, 1.6393e-07, -1.8961e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2491, None),  # 1
    (1.9433, 0.2753, 1.55),
    (1.9312, 0.1059, None),
    (2.0409, 0.5738, 1.55),
    (-20.2365, 0.03, None),  # 5
    (10.12, 0.24, 1.67),
    (2.934, 0.3831, None),
    (7.8786, 0.4174, 1.65),
    (24.3391, 0.4369, None),
    (-11.7906, 0.4683, 1.55),  # 10
    (-3.1117, 0.03, None),
    (2.1215, 0.24, 1.65),
    (2.1773, 0.4855, None),
    (1.3407, 0.24, 1.55),
    (0.8195, 0.2467, None),  # 15
    (0.0, 0.2205, 1.52),
    (0.0, 0.6067, None),  # 17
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
