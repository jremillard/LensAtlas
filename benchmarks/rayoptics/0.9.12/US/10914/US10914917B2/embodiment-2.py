"""Miniature camera lens, 6 elements, 3.876 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.40209, -0.026095105, -0.014604988, -0.019652951, 0.024125043, -0.000383019, -0.00626279, -0.008920155),
    2: (2.6772, -0.031511682, -0.070613841, 0.043459936, 0.014335086, -0.026107281, -0.033151958, 0.006523946),
    3: (6.9384, 0.011292685, -0.046691476, -0.045665179, 0.017497556, -0.008884113, 0.012990952, -0.056413881),
    4: (-6645.1, -0.075450056, 0.019801503, -0.13000333, 0.061021612, 0.009586119, -0.013226554, 0.000689725),
    5: (-3.8876, -0.1441568, 0.031366281, -0.025790596, -0.032529306, 0.084063941, -0.033187541, 0.000960674),
    6: (-8.6699, -0.014356232, 0.035454287, -0.1367774, 0.20144936, -0.1232042, 0.033924443, -0.003916288),
    7: (-31.392, 0.007320019, -0.015463916, 0.066587771, -0.056179961, -0.002833615, 0.025023602, -0.008977866),
    8: (758.22, -0.02006248, -0.080412969, 0.12585518, -0.09685243, 0.042827189, -0.006497238, -0.000269844),
    9: (-91.138, 0.14776729, -0.29568231, 0.39394075, -0.43821696, 0.30549659, -0.11632111, 0.017857252),
    10: (-6.0488, -0.094010687, 0.21138065, -0.26258929, 0.1743238, -0.065257691, 0.0127, -0.000979),
    11: (-12.054, -0.094010687, 0.03088714, -0.003191194, 4.84797e-05, 4.17e-05, 1.49e-06, -9.99e-07),
    12: (-7.1714, -0.13760074, 0.015951586, -0.002679774, 0.000183811, 2.81e-06, -6.42e-07, -2.49e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.541, 0.22, 1.551),  # 1
    (3.044, 0.046, None),
    (3.085, 0.614, 1.642),
    (23.96, 0.04, None),
    (3.973, 0.429, 2.007),  # 5
    (2.521, 0.182, None),
    (5.663, 0.515, 1.548),
    (-38.373, 0.465, None),
    (-3.893, 0.458, 1.666),
    (-6.28, 0.095, None),  # 10
    (1.598, 0.982, 1.82),
    (1.285, 0.499, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.492, None),  # 14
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
