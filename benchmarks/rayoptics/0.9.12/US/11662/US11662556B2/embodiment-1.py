"""Miniature camera lens, 8 elements, 5.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0078992, 0.00068842, -0.0020199, 0.0015124, -0.00080702, 0.00025787, -5.2355e-05, 5.0863e-06, 1.2774e-07),
    2: (-5.5539, -0.0055365, -0.011616, 0.0033101, -0.00054319, 6.9849e-05, -1.1832e-06, -3.2826e-07, 0.0, 0.0),
    3: (-10.3775, 0.022929, -0.030771, 0.0087348, -0.00071816, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-99.0, -0.024174, 0.01104, -0.0023909, -0.0012457, 0.0007931, -0.00016191, 1.1943e-05, 0.0, 0.0),
    5: (-12.9855, -0.025172, 0.012793, 0.010289, -0.013362, 0.0052214, -0.00089188, 5.7719e-05, 0.0, 0.0),
    6: (1.3895, -0.030104, 0.0015108, 0.0092813, -0.0085737, 0.0024102, -0.00013136, -3.0765e-05, 0.0, 0.0),
    7: (99.0, -0.0096024, 0.0070183, -0.014851, 0.009409, -0.0028317, 0.00031628, 0.0, 0.0, 0.0),
    8: (73.9417, 0.010131, 0.0081996, -0.018198, 0.0077049, -0.0015148, 0.00013224, 0.0, 0.0, 0.0),
    9: (99.0, -0.00028576, -0.0016163, -0.0067933, 0.0028539, -0.00061004, 0.0001664, -0.0022781, 0.0, 0.0),
    10: (-99.0, 0.015394, -0.017886, 0.002382, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-82.1819, 0.03437, -0.014063, 0.00121, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (41.9136, -0.065274, 0.026673, -0.0066092, 0.00076587, 0.00012933, -5.99e-05, 8.3487e-06, -4.3386e-07, 0.0),
    13: (-8.0705, 0.043736, -0.030676, 0.010893, -0.003872, 0.0010202, -0.00016167, 1.3561e-05, -4.5991e-07, 0.0),
    14: (-28.3087, 0.083579, -0.041591, 0.0093789, -0.0012568, 9.915e-05, -4.2317e-06, 7.791e-08, -1.7428e-10, 0.0),
    15: (-6.0107, -0.10008, 0.0222, -0.0028601, 0.00026883, -1.8893e-05, 8.8833e-07, -2.1948e-08, 1.5328e-10, 0.0),
    16: (-3.9996, -0.070642, 0.01814, -0.0035883, 0.00044266, -2.6801e-05, 2.3449e-07, 4.8863e-08, -1.6229e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7557, 0.7116, 1.546),  # 1
    (2.929, 0.1885, None),
    (2.9328, 0.7113, 1.546),
    (143.6125, 0.0314, None),
    (5.1443, 0.32, 1.678),  # 5
    (2.9059, 0.5107, None),
    (20.1332, 0.4388, 1.546),
    (-28.6431, 0.1402, None),
    (-20.7595, 0.3, 1.678),
    (43.1035, 0.2074, None),  # 10
    (-4.8692, 0.4999, 1.598),
    (-19.3164, 0.03, None),
    (1.7762, 0.607, 1.587),
    (3.6816, 0.6981, None),
    (2.0769, 0.5021, 1.536),  # 15
    (1.4809, 0.8622, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3309, None),  # 18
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
