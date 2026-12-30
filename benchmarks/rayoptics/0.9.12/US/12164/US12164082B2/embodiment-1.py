"""Miniature camera lens, 7 elements, 1.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (29.8481, 0.65969, -1.0002, 1.3723, -1.2692, 0.50543, 0.0, 0.0),
    2: (-4.3602, 1.3073, -0.9178, 3.5807, -4.2268, 10.961, 0.0, 0.0),
    3: (-0.7982, 0.23775, -0.56415, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-43.5342, -0.78742, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.5357, -0.65545, -0.31712, -1.4997, 6.254, -7.9305, 4.6976, 0.0),
    6: (-11.6388, -0.12962, -0.27596, -0.11207, 0.58726, -0.24798, 0.0, 0.0),
    7: (2.0805, -0.42531, 0.96382, -2.1936, 4.0935, -6.1861, 5.6124, -2.1606),
    8: (-0.2323, -1.5093, 9.1005, -30.209, 61.358, -72.182, 44.836, -11.288),
    9: (4.0565, -1.4214, 9.6181, -31.351, 60.189, -66.848, 39.605, -9.7218),
    10: (1.1963, -0.07709, 1.6661, -6.2826, 10.601, -8.7421, 3.4651, -0.52846),
    11: (-2.3012, 1.1774, -3.4181, 4.7606, -6.0129, 5.8183, -2.9947, 0.59202),
    12: (-29.4346, 1.5515, -4.2232, 5.7189, -4.5842, 2.1763, -0.56194, 0.06034),
    13: (-0.8786, -0.99206, -0.10546, 1.7336, -2.1626, 1.2565, -0.36155, 0.041315),
    14: (-2.5526, -0.55695, 0.52914, -0.31692, 0.11452, -0.02267, 0.0018805, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (100.0, 0.28, 1.78),  # 1
    (2.0143, 0.2603, None),
    (4.0994, 0.5505, 1.59),
    (-3.9761, 0.0615, None),
    (2.3012, 0.25, 1.67),  # 5
    (1.8103, 0.0532, None),
    (1.7487, 0.8443, 1.55),
    (-1.3194, 0.03, None),
    (-2.3209, 0.25, 1.67),
    (-2.7108, 0.03, None),  # 10
    (9.5113, 0.28, 1.65),
    (5.3148, 0.0347, None),
    (0.6707, 0.3011, 1.54),
    (0.4872, 0.5191, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.3, None),  # 16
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
