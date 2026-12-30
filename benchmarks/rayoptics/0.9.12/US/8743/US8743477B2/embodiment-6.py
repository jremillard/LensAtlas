"""Miniature camera lens, 6 elements, 2.78 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-15.861, -0.041019, 0.13503, -0.13108, -1.5676, 3.7166, -2.7522),
    3: (0.39355, -0.53406, 0.82411, -1.2546, 0.080106, 0.66949, -0.34243),
    4: (-4.1753, -0.26421, 0.83431, -1.2564, -0.74542, 3.689, -3.3569),
    5: (-11.038, -0.24745, 0.333, -0.45103, 0.3103, -0.27082, 0.044876),
    6: (-6.2262, -0.1613, -0.035151, -0.057648, -0.086354, 0.20927, -0.050723),
    7: (-30.0, 0.023409, -0.22079, -0.014521, -0.013994, 0.076719, 0.0066261),
    8: (-1.2357, 0.45328, -0.79096, 1.0881, -1.0045, 0.58078, -0.14339),
    9: (-0.92516, 0.15717, -0.22311, 0.34617, -0.25576, 0.101, -0.017529),
    10: (-2.2956, -0.15807, 0.18951, -0.11092, 0.015829, 0.0077109, -0.0023828),
    11: (-3.8372, -0.03814, -0.0024188, 0.10919, -0.08566, 0.025494, -0.0027538),
    12: (-7.8885, -0.11008, 0.033376, -0.0064316, 0.00089833, 0.0001251, -6.1996e-05),
    13: (-3.8464, -0.078848, 0.027735, -0.0074213, 0.0010635, -5.0105e-05, -2.3416e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.048, None),  # 1
    (2.189, 0.221, 1.634),
    (1.602, 0.109, None),
    (1.305, 0.35, 1.53),
    (1.963, 0.114, None),  # 5
    (1.899, 0.503, 1.535),
    (-7.639, 0.308, None),
    (-0.833, 0.24, 1.608),
    (-1.973, 0.04, None),
    (9.467, 0.628, 1.53),  # 10
    (-1.125, 0.035, None),
    (1.77, 0.562, 1.535),
    (0.828, 0.8, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.234, None),  # 15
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
