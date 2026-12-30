"""Camera lens, 7 elements, 4.1 mm, f/1.667. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.804, 0.0156, 0.0271, -0.0389, 0.0148, 0.0472, -0.0717, 0.0398, -0.0082, 0.0),
    2: (8.8405, -0.0655, 0.0311, 0.1425, -0.424, 0.5691, -0.4286, 0.1738, -0.0297, 0.0),
    3: (-12.163, -0.141, 0.214, -0.1913, 0.1405, -0.0962, 0.0577, -0.0201, 0.0025, 0.0),
    4: (-0.4248, -0.0825, 0.07, 0.3355, -1.1524, 1.8742, -1.6953, 0.823, -0.1654, 0.0),
    5: (0.0, -0.0664, 0.0699, -0.2385, 0.3963, -0.4248, 0.2636, -0.0832, 0.0101, 0.0),
    6: (0.0, -0.0849, 0.0295, -0.0243, -0.1324, 0.2622, -0.2505, 0.1282, -0.0271, 0.0),
    7: (47.712, -0.1968, 0.1845, -0.4516, 0.7265, -0.7784, 0.4942, -0.1584, 0.0188, 0.0),
    8: (85.667, -0.1837, 0.2201, -0.4192, 0.411, -0.1856, 0.0288, 0.0034, -0.001, 0.0),
    9: (-99.0, -0.2337, 0.709, -1.2742, 1.1966, -0.6217, 0.1784, -0.0262, 0.0015, 0.0),
    10: (0.797, 0.0272, 0.0522, -0.2244, 0.1994, -0.0797, 0.0164, -0.0017, 7e-05, 0.0),
    11: (-98.299, 0.163, -0.2325, 0.1653, -0.0832, 0.026, -0.0046, 0.0004, -2e-05, 0.0),
    12: (-4.1083, 0.2226, -0.2311, 0.1457, -0.0646, 0.0193, -0.0035, 0.0004, -1e-05, 0.0),
    13: (-0.7417, -0.0584, -0.1316, 0.1263, -0.0468, 0.0093, -0.001, 6e-05, -2e-06, 0.0),
    14: (-1.2275, -0.2296, 0.1081, -0.0388, 0.0105, -0.002, 0.0003, -2e-05, 8e-07, -1e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7502, 0.6827, 1.544),  # 1
    (7.4508, 0.1001, None),
    (5.377, 0.22, 1.661),
    (2.7475, 0.3546, None),
    (6.4235, 0.4429, 1.544),  # 5
    (11.4085, 0.2358, None),
    (9.7643, 0.2971, 1.544),
    (21.6599, 0.2322, None),
    (-3.7199, 0.2363, 1.544),
    (-3.8701, 0.1, None),  # 10
    (5.6702, 0.5693, 1.544),
    (-2.6494, 0.3771, None),
    (-6.4349, 0.32, 1.544),
    (1.6732, 0.1493, None),
    (0.0, 0.11, None),  # 15
    (0.0, 0.63, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
