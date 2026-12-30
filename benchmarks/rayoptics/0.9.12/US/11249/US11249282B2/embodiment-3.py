"""Miniature camera lens, 7 elements, 4.3 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.18304, 0.0054817, -0.0055651, 0.016469, -0.018965, 0.010402, -0.0025404, 0.0, 0.0, 0.0),
    3: (40.381, -0.071422, 0.13018, -0.15666, 0.10131, -0.03301, 0.003666, 0.0, 0.0, 0.0),
    4: (2.7089, -0.10416, 0.14825, -0.1524, 0.0955, -0.02399, 0.0012561, 0.0, 0.0, 0.0),
    5: (-0.68391, -0.037841, 0.022533, 0.010764, -0.021449, 0.017188, 0.0, 0.0, 0.0, 0.0),
    7: (-98.691, -0.012777, -0.057926, 0.098269, -0.15244, 0.11161, -0.027927, 0.0, 0.0, 0.0),
    8: (90.0, -0.027053, -0.14883, 0.29311, -0.35997, 0.22482, -0.055475, 0.0, 0.0, 0.0),
    9: (-6.0427, -0.1033, -0.078431, 0.069485, -0.050076, 0.013949, 0.0, 0.0, 0.0, 0.0),
    10: (-11.949, -0.077113, -0.0066587, -0.0077426, -0.0086758, 0.025882, -0.019722, 0.0051824, 0.0, 0.0),
    11: (4.9982, -0.19509, 0.31342, -0.35307, 0.2459, -0.10489, 0.024389, -0.0023159, 0.0, 0.0),
    12: (-14.278, -0.3645, 0.28978, -0.18793, 0.084904, -0.021705, 0.002801, -0.000145, 0.0, 0.0),
    13: (-4.946, -0.080029, 0.046355, -0.017498, -0.01987, 0.015153, -0.0039168, 0.00044702, -1.9118e-05, -2.7006e-08),
    14: (-12.716, 0.14125, -0.053455, -0.014301, 0.0079475, 0.00043603, -0.00067431, 0.0001164, -6.3588e-06, 0.0),
    15: (0.32369, -0.16042, 0.067947, -0.0050979, -0.0018656, 0.00034917, 1.3763e-05, -8.7189e-06, 8.4136e-07, 0.0),
    16: (-11.395, -0.12745, 0.076868, -0.034696, 0.011213, -0.0024676, 0.00035053, -3.0261e-05, 1.4321e-06, -2.8332e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.548, None),  # 1
    (1.844, 0.792, 1.545),
    (9.293, 0.03, None),
    (4.359, 0.22, 1.669),
    (2.677, 0.275, None),  # 5
    (0.0, 0.083, None),
    (27.418, 0.386, 1.544),
    (-162.47, 0.134, None),
    (6.719, 0.28, 1.669),
    (5.697, 0.328, None),  # 10
    (20.122, 0.399, 1.566),
    (2.379, 0.109, None),
    (1.732, 0.563, 1.544),
    (-2.587, 0.411, None),
    (-4.269, 0.358, 1.534),  # 15
    (1.932, 0.4, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.415, None),  # 18
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))
