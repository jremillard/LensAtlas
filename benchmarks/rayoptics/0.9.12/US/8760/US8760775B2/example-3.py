"""Miniature camera lens, 5 elements, 3.74 mm, f/2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36447, -0.131527, 2.285851, -4.106738, -2.798496, 14.18761, 45.22155, -236.5892, 272.3618, 148.6213, -295.187, -501.7329, 961.7297, -326.4623, -90.70377),
    2: (-59.62706, -0.04802376, 0.07282633, -0.3638545, -5.087103, 34.21854, -90.59042, 123.5046, -95.84214, -75.02028, 704.3104, -1643.416, 1784.396, -879.2943, 138.7725),
    3: (-96.65287, 0.09566805, -1.882584, 3.615102, 5.027546, -24.23555, 23.09367, 4.935846, 10.48989, -44.28419, -62.88409, 218.1675, -164.1527, 15.15501, 16.73175),
    4: (5.802951, 0.01593638, -0.6590977, 0.8676877, 3.125693, -4.950269, -1.211629, 4.111547, -0.1504428, 10.05233, -16.59592, -5.24831, 23.691, -16.23323, 2.957348),
    5: (-101.0, -0.0181342, 0.6527152, -4.330711, 10.31798, -11.54967, 1.736588, 14.31842, -13.34381, -5.631732, -18.30514, 78.89286, -60.12395, -8.206386, 15.71963),
    6: (-3.124792, -0.00139266, -0.2330786, -0.9964732, 3.965864, -9.577997, 15.94152, 8.785592, -122.328, 279.1393, -298.7356, 146.4879, -14.97468, -7.247687, -0.2001708),
    7: (-100.5514, -0.2576782, 3.549791, -42.49244, 241.5782, -837.0678, 1820.84, -2329.429, 1140.105, 1269.588, -2507.498, 1569.626, -189.7059, -213.1013, 73.34977),
    8: (-12.15105, -0.530006, -0.01329349, 0.244357, 0.3920565, -1.949682, 1.889897, 0.06173665, -0.3713736, -0.6162899, 0.4782597, 0.09366505, -0.1152005, 0.0003141877, 0.007593481),
    9: (-35.42863, -0.0348099, -1.029706, 0.3043679, 1.345378, -0.3580015, -1.186126, 0.6637075, 0.2324728, -0.2119073, -0.007833306, 0.01765755, 0.01046314, -0.006747899, 0.0009602326),
    10: (-4.350689, 0.08867505, -1.347263, 2.204982, -1.819726, 1.726757, -1.768269, 0.5367839, 0.826057, -0.8747282, 0.2818861, 0.01875721, -0.03392796, 0.007613571, -0.0005126563),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1695, 0.4492, 1.533914),  # 1
    (21.4195, 0.0999, None),
    (-2.2911, 0.35, 1.633506),
    (-52.9388, 0.1007, None),
    (2.1815, 0.3998, 1.533914),  # 5
    (6.4423, 0.6867, None),
    (-368.9389, 0.4999, 1.533914),
    (0.9379, 0.0999, None),
    (1.1692, 0.4252, 1.533914),
    (2.7879, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.269072, None),  # 12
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
