"""Miniature camera lens, 4 elements, 2.65 mm, f/2.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    2: (-9.2856134, -0.055853104, 0.54822704, -0.46816001, -0.26647853, -0.12674755, 1.4970918, -0.58897772, -2.4827063, 1.7567785, 0.29943378, -5.0148823e-12, -1.3705198, -2.5146412e-28, 0.55355197),
    3: (7.7702124, -0.027454419, -0.099296948, -0.091919408, -0.047232353, 0.084475808, -0.91639038, 0.5729518, 0.93721561, -0.38305111, -2.1131148, -1.5716508e-25, 1.833577, -2.5146412e-28, -0.51534819),
    4: (-14.718628, 0.056783412, -0.27718524, -0.95738293, 1.9470629, 0.229416, -3.7318661, -0.23222501, 5.4436951, -0.11107211, -5.6755063, 0.0, 3.8815535, 0.0, -1.5524709),
    5: (-3.7576549, 0.14569583, -0.68742903, -0.042366175, 0.97305669, -0.089954476, -1.4303081, -0.044183625, 1.9220979, 0.045621112, -1.4069727, 0.0, 0.71242492, 0.0, -0.19401883),
    6: (-0.47239479, 0.21006921, -0.49702535, 0.19748522, 0.032134083, -0.02741044, -0.11298202, 0.23348291, -0.12514579, 0.0062275214, 0.0034762304, 0.0, 0.0057650225, 0.0, -0.0033255713),
    7: (-4.5559493, 0.072337725, 0.27655364, -0.34892422, 0.069784557, 0.11926068, -0.049486173, -0.039936559, 0.014031392, 0.0063719484, 0.0030937212, 0.0, -0.0024707841, 0.0, 0.00027925553),
    8: (0.0359865, -0.097897414, -0.21872276, -0.025470828, 0.1875195, -0.012616736, -0.064198229, 0.0003548716, 0.018725334, 0.00046624487, -0.0030883719, -5.9914603e-05, 0.00012891564, -2.5146412e-28, 1.6832092e-05),
    9: (-5.4626661, 0.027707333, -0.15613596, -0.00028170487, 0.09397419, -0.0076624708, -0.021641701, -0.0014325683, 0.0011309248, 0.0003958114, 0.00082903232, 3.3156231e-06, -0.00024623017, -2.5146412e-28, 2.3283048e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.108, None),  # 1
    (1.476, 0.62, 1.533892),
    (8.052, 0.4, None),
    (7.47, 0.351, 1.633463),
    (7.051, 0.255, None),  # 5
    (4.271, 0.51, 1.533892),
    (-3.858, 0.35, None),
    (3.504, 0.38, 1.533892),
    (0.843, 0.456, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
