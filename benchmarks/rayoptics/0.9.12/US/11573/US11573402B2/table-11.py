"""Wide-angle lens, 6 elements, 4.75 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.5137, 0.14702, -0.061899, -0.060331, 0.28201, -0.45198, 0.41095, -0.22099, 0.065449, -0.0083029),
    2: (2.2688, -0.062324, 0.0343, 0.072668, -0.22748, 0.31526, -0.26592, 0.13774, -0.04006, 0.0049196),
    3: (74.51, -0.12384, 0.19884, -0.23008, 0.44019, -0.80023, 0.92058, -0.61169, 0.21704, -0.031945),
    4: (1.9444, -0.080492, 0.20512, -0.40213, 1.2715, -2.9866, 4.3529, -3.7409, 1.745, -0.33855),
    5: (99.0, -0.097584, 0.13081, -0.45758, 0.92984, -1.0389, 0.37802, 0.37517, -0.42967, 0.12581),
    6: (0.0, -0.14809, 0.095116, -0.062865, -0.10104, 0.30984, -0.42983, 0.34424, -0.14513, 0.024472),
    7: (0.0, -0.22916, 0.17879, -0.32659, 0.69921, -1.0189, 0.85676, -0.39107, 0.087364, -0.0070896),
    8: (-37.8872, -0.16903, 0.077617, -0.089332, 0.18656, -0.2554, 0.19784, -0.085626, 0.019512, -0.0018306),
    9: (0.0, -0.013397, -0.084628, 0.12328, -0.14489, 0.11532, -0.058829, 0.018047, -0.0029716, 0.00019999),
    10: (-1.3577, 0.027047, -0.037577, 0.030282, -0.02562, 0.016283, -0.0058087, 0.0011242, -0.00011149, 4.4478e-06),
    11: (-0.8534, -0.17781, 0.10908, -0.061328, 0.028099, -0.0081031, 0.0014126, -0.00014608, 8.2882e-06, -1.9934e-07),
    12: (-16.872, -0.075107, 0.029069, -0.0083105, 0.0012793, -1.6386e-05, -3.0706e-05, 5.3314e-06, -3.788e-07, 1.011e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7431, 0.783, 1.55),  # 1
    (7.3165, 0.1204, None),
    (13.802, 0.2447, 1.67),
    (4.3702, 0.3459, None),
    (19.7648, 0.5086, 1.55),  # 5
    (21.7715, 0.1419, None),
    (16.0773, 0.2891, 1.67),
    (17.6107, 0.3861, None),
    (85.998, 0.546, 1.55),
    (-2.4101, 0.5686, None),  # 10
    (-5.4888, 0.514, 1.55),
    (2.3989, 0.6411, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2954, None),  # 14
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
