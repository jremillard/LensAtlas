"""Wide-angle lens, 6 elements, 1.57 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-20.9643, 0.3015, -0.33779, 0.28184, -0.16462, 0.066552, -0.018144, 0.0031711, -0.00032026, 1.4196e-05),
    2: (-99.0, 0.85581, -1.5324, 3.3084, -6.7188, 10.744, -11.707, 8.0033, -3.0645, 0.49622),
    3: (0.197, 0.044091, -0.15959, 0.27287, 1.9492, -11.65, 29.121, -40.376, 29.322, -8.5688),
    4: (1.2039, 0.11884, -0.58665, 6.7447, -39.979, 151.33, -370.56, 551.59, -449.86, 155.08),
    6: (-5.0006, 0.062159, -2.4234, 53.626, -730.38, 5980.7, -30174.0, 91432.0, -152440.0, 107090.0),
    7: (2.9811, -0.2049, 0.68431, -6.9301, 49.364, -239.75, 746.23, -1431.7, 1536.3, -708.46),
    8: (38.1105, -0.78655, 1.9831, -9.5774, 34.633, -82.868, 113.84, -64.262, -26.053, 38.975),
    9: (-35.5848, -0.41433, 0.66282, -1.0205, 1.5213, -2.0512, 2.2163, -1.6238, 0.68907, -0.126),
    10: (-65.918, -0.23833, 0.3098, -0.041334, -0.53632, 0.87542, -0.6512, 0.24442, -0.039126, 0.00080958),
    11: (-0.0481, -0.49535, 1.5871, -3.2235, 4.4822, -4.0767, 2.3742, -0.84863, 0.16903, -0.014349),
    12: (-3.8018, -0.090017, -0.29361, 0.40251, -0.25007, 0.089313, -0.019813, 0.0027788, -0.00023122, 8.7541e-06),
    13: (-2.0398, -0.27028, 0.14987, -0.047787, 0.008116, -0.00023434, -0.00021871, 5.0024e-05, -4.7881e-06, 1.781e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.5431, 0.2775, 1.55),  # 1
    (-100.0, 0.6733, None),
    (1.6054, 0.3182, 1.68),
    (2.1317, 0.3497, None),
    (0.0, 0.01, None),  # 5
    (2.6398, 0.6734, 1.55),
    (-1.6132, 0.2485, None),
    (-5.0376, 0.3168, 1.68),
    (2.089, 0.0376, None),
    (3.5055, 0.9711, 1.55),  # 10
    (-1.6075, 0.303, None),
    (0.6854, 0.3453, 1.55),
    (0.5807, 0.5709, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2067, None),  # 15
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
