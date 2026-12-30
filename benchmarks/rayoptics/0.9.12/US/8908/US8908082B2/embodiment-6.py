"""Miniature camera lens, 4 elements, 2.7 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    2: (-9.1603946, -0.011694999, 0.56896742, -0.3746843, -0.30454624, -0.24943328, 1.4702127, -0.27611724, -2.4827063, 1.7567785, 0.29943398, 0.0, -1.3705198, 0.0, 0.55355197),
    3: (3.0920418, -0.013022885, -0.091477669, -0.056149675, -0.041094439, 0.05777754, -0.94648257, 0.5487142, 0.91339186, -0.38305111, -2.1131147, 0.0, 1.833577, 0.0, -0.51534819),
    4: (-16.6884, -0.0088566384, -0.29158874, -1.0505265, 1.915566, 0.25212638, -3.7072786, -0.21060902, 5.4400248, -0.11123322, -5.6755133, 0.0, 3.8815535, 0.0, -1.5524709),
    5: (-1.76205498, 0.099575501, -0.73660248, -0.0078785101, 0.98284981, -0.093521328, -1.4240651, -0.025861941, 1.9519271, 0.069864313, -1.406979, 0.0, 0.71242487, 0.0, -0.19401883),
    6: (1.3393591, 0.11562715, -0.28403461, 0.067245531, 0.071095838, -0.0063208286, -0.16999207, 0.2278316, -0.10732414, 0.0066612657, 0.0030990097, 0.0, 0.0057650225, 0.0, -0.0033255713),
    7: (-4.8928334, 0.023377802, 0.26438606, -0.26603805, 0.063649841, 0.098190394, -0.055726696, -0.040232108, 0.019259687, 0.0052899585, 0.0030432728, 0.0, -0.0024707841, 0.0, 0.00027925553),
    8: (-12.056798, -0.12722516, -0.1553531, -0.011098957, 0.17644727, -0.010506658, -0.063804388, 0.00024019079, 0.018340038, 0.00043511741, -0.0030906555, -4.4748489e-05, 0.00012891564, 0.0, 1.6832092e-05),
    9: (-5.7046216, -0.080109382, -0.030834281, -0.026466675, 0.069497366, -0.0087954097, -0.020138791, 0.0006008269, 0.0017861753, 0.00021195039, 0.00069941739, 3.0355109e-06, -0.00024623017, 0.0, 2.3283048e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.108, None),  # 1
    (1.311, 0.62, 1.533892),
    (7.854, 0.401, None),
    (-5.669, 0.355, 1.633463),
    (8.23, 0.222, None),  # 5
    (3.5, 0.563, 1.533892),
    (-1.514, 0.331, None),
    (27.55, 0.393, 1.533892),
    (0.871, 0.508, None),  # 9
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
