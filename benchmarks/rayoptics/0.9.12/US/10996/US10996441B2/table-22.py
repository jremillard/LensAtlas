"""Miniature camera lens, 7 elements, 4.26 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.2575, 0.0162, 0.00507, -0.0643, 0.134, -0.171, 0.135, -0.0638, 0.0167, -0.00191),
    2: (-10.8586, 0.0115, -0.101, 0.117, -0.117, 0.138, -0.111, 0.0503, -0.0103, 0.000424),
    3: (-7.5886, 0.0559, -0.0818, -0.0278, 0.277, -0.499, 0.546, -0.367, 0.136, -0.0212),
    4: (-8.2165, -0.0197, -0.16, 0.243, -0.133, 0.0229, -0.0639, 0.105, -0.0579, 0.0106),
    5: (0.0, -0.0602, -0.119, 0.501, -0.957, 1.41, -1.56, 1.12, -0.443, 0.0725),
    6: (-1.8824, -0.0295, -0.0497, 0.543, -1.5, 2.53, -2.72, 1.77, -0.615, 0.0851),
    7: (0.0, -0.0608, 0.042, -0.629, 2.38, -5.12, 6.71, -5.34, 2.37, -0.448),
    8: (50.0, 0.0018, -0.0482, -0.0999, 0.115, -0.035, -0.0039, -0.00404, 0.0129, -0.00467),
    9: (0.0, -0.0564, 0.331, -0.933, 1.49, -1.69, 1.29, -0.596, 0.15, -0.0158),
    10: (-93.6073, -0.259, 0.502, -0.756, 0.786, -0.6, 0.323, -0.111, 0.0215, -0.00175),
    11: (-10.8108, -0.145, 0.195, -0.253, 0.232, -0.162, 0.0732, -0.0199, 0.00298, -0.000192),
    12: (0.0, -0.0365, 0.0342, -0.0319, 0.0278, -0.0256, 0.0136, -0.00373, 0.000504, -2.68e-05),
    13: (-0.7998, 0.0284, 0.0114, -0.0254, 0.0226, -0.00923, 0.00206, -0.000263, 1.81e-05, -5.28e-07),
    14: (0.0, 0.00612, -0.0176, 0.00726, -0.00102, -0.000246, 0.000118, -1.88e-05, 1.42e-06, -4.26e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.035, 0.4728, 1.54),  # 1
    (3.0849, 0.1042, None),
    (2.4001, 0.5989, 1.55),
    (13.0142, 0.0326, None),
    (7.0175, 0.21, 1.67),  # 5
    (3.1579, 0.39, None),
    (21.3641, 0.405, 1.55),
    (-17.3379, 0.1896, None),
    (-7.4987, 0.3388, 1.67),
    (39.4203, 0.2446, None),  # 10
    (2.209, 0.566, 1.55),
    (-5.6045, 0.4, None),
    (-1.4326, 0.3, 1.54),
    (29.5967, 0.5503, None),
    (0.0, 0.2662, 1.52),  # 15
    (0.0, 0.105, None),  # 16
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
