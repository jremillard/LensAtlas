"""Miniature camera lens, 6 elements, 3.95 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0146, -0.00077162, -0.0043655, 0.053153, -0.19167, 0.37214, -0.43617, 0.30496, -0.11759, 0.018985),
    2: (-58.3978, -0.09347, 0.39236, -1.0142, 1.9951, -3.0139, 3.2904, -2.398, 1.0282, -0.19396),
    4: (-6.406, -0.16533, 0.51388, -0.75235, -0.11536, 3.4784, -8.1209, 9.4782, -5.7552, 1.4495),
    5: (-1.6081, -0.090491, 0.28011, -0.23672, -0.75047, 4.0019, -9.3432, 13.199, -10.843, 4.0189),
    6: (-95.7325, -0.09167, -0.047733, 0.59891, -5.0309, 21.156, -52.012, 74.723, -58.319, 19.192),
    7: (99.0, -0.10753, -0.14497, 0.89649, -3.6108, 8.3949, -12.307, 11.224, -5.8011, 1.3017),
    8: (-29.0116, -0.21862, 0.11189, -0.44952, 1.6998, -4.0028, 5.3599, -3.9545, 1.5188, -0.24309),
    9: (-99.0, -0.20637, 0.11557, -0.31317, 0.90238, -1.518, 1.4891, -0.82583, 0.23983, -0.02844),
    10: (99.0, -0.053842, 0.012241, -0.30706, 0.80354, -1.0427, 0.79247, -0.36112, 0.091126, -0.0097116),
    11: (-6.8245, -0.11734, 0.18755, -0.37758, 0.48157, -0.34483, 0.14457, -0.0356, 0.0047912, -0.00027282),
    12: (-3.2747, -0.15411, -0.002003, 0.089531, -0.055964, 0.017263, -0.0031306, 0.00033992, -2.0525e-05, 5.3098e-07),
    13: (-10.4966, -0.15261, 0.10559, -0.056017, 0.021015, -0.0054993, 0.00096483, -0.00010772, 6.9626e-06, -1.9961e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5707, 0.776, 1.55),  # 1
    (13.2858, 0.1399, None),
    (0.0, -0.085, None),
    (4.6666, 0.2, 1.67),
    (2.2866, 0.2877, None),  # 5
    (21.1616, 0.4072, 1.55),
    (-32.2045, 0.2265, None),
    (-11.1589, 0.3, 1.67),
    (-32.3603, 0.2553, None),
    (1584.6245, 0.6582, 1.55),  # 10
    (-1.2324, 0.2482, None),
    (-3.1158, 0.3167, 1.54),
    (1.4588, 0.2369, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.6226, None),  # 15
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
