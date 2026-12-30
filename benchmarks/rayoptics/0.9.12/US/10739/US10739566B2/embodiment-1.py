"""Miniature camera lens, 5 elements, 3.2203443 mm, f/1.961. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.99484, -0.050925, 0.16936, -1.2939, 5.0759, -13.103, 21.287, -21.207, 11.658, -2.6989),
    2: (-4.9678, 0.016007, -0.23523, 1.9422, -10.971, 36.293, -74.063, 90.347, -60.072, 16.723),
    3: (4.6353, -0.061302, 0.049132, -1.2504, 6.7277, -21.944, 42.269, -46.087, 24.18, -3.3537),
    4: (-6.8882, -0.27997, 0.70602, -2.3732, 4.4327, -3.2055, -5.5254, 15.792, -14.954, 5.2807),
    5: (-42.717, -0.46267, 1.2516, -4.7971, 14.121, -31.191, 47.998, -48.4, 28.86, -7.7203),
    6: (20.507, -0.22423, 0.23486, -0.32297, 0.15343, 0.27605, -0.61444, 0.52621, -0.20159, 0.027261),
    7: (-2.7812, -0.054401, -0.15043, 0.59712, -1.6503, 2.7845, -2.8372, 1.7015, -0.54742, 0.072473),
    8: (-0.93003, -0.0084513, 0.23256, -0.64427, 0.97819, -0.9319, 0.56659, -0.20825, 0.041705, -0.003484),
    9: (-42.583, -0.19195, 0.1385, -0.075809, 0.03245, -0.0099894, 0.0020819, -0.00027676, 2.1138e-05, -7.0595e-07),
    10: (-5.5966, -0.12564, 0.080795, -0.03945, 0.013421, -0.0031349, 0.00049089, -4.9142e-05, 2.8425e-06, -7.2311e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.54, 0.401, 1.5445),  # 1
    (3.386, 0.375, None),
    (-8.225, 0.403, 1.8059),
    (-2.206, 0.03, None),
    (-6.225, 0.27, 1.6713),  # 5
    (6.398, 0.569, None),
    (-2.456, 0.746, 1.615),
    (-1.104, 0.245, None),
    (2.12, 0.392, 1.6448),
    (0.863, 0.3, None),  # 10
    (0.0, 0.11, 1.516),
    (0.0, 0.656, None),  # 12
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
