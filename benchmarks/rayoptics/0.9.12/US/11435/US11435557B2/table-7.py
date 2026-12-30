"""Miniature camera lens, 8 elements, 6.20 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.80532, 0.0028, 0.00157, -0.00146, 0.00102, -0.00046, 0.00013, -2e-05, 2.38e-06, -1.05e-07),
    2: (-26.3981, 0.00909, -0.00368, -0.0032, 0.00361, -0.00152, 0.00036, -5e-05, 3.71e-06, -1.22e-07),
    3: (-0.62707, 0.0109, -0.00139, -0.01158, 0.0101, -0.00399, 0.00088, -0.00011, 7.79e-06, -2.32e-07),
    4: (1.93822, 0.01445, -0.0035, -0.01351, 0.01435, -0.00679, 0.00176, -0.00025, 1.8e-05, -4.54e-07),
    5: (2.62662, -0.00534, -0.00282, -0.00991, 0.01591, -0.01013, 0.00349, -0.00068, 6.97e-05, -2.94e-06),
    6: (-3.06613, -0.00339, -0.01006, 0.00992, -0.00362, 0.00048, 3e-05, 1e-05, -9.12e-06, 1.16e-06),
    7: (0.0, -0.00695, -0.01, 0.01513, -0.01791, 0.01222, -0.00497, 0.00118, -0.000149, 7.71e-06),
    8: (0.0, -0.02016, 0.01573, -0.0235, 0.01861, -0.00935, 0.00293, -0.00055, 5.51e-05, -2.32e-06),
    9: (-7.31662, -0.04572, 0.02572, -0.02413, 0.015, -0.00646, 0.00183, -0.00031, 2.92e-05, -1.12e-06),
    10: (-43.3819, -0.04334, 0.02495, -0.01738, 0.00813, -0.00272, 0.00064, -0.0001, 8.24e-06, -2.96e-07),
    11: (-35.9092, -0.02972, 0.02547, -0.01339, 0.00437, -0.00106, 0.00019, -2e-05, 1.77e-06, -5.42e-08),
    12: (-1.21289, 0.02201, -0.00635, 0.00165, -0.00058, 0.00013, -2e-05, 0.0, -3.62e-08, 4.73e-10),
    13: (7.57, 0.0354, -0.01697, 0.0032, -0.00034, 2e-05, 0.0, 0.0, 3.54e-09, -4.99e-11),
    14: (5.20574, 0.02975, -0.01509, 0.00308, -0.0004, 4e-05, 0.0, 0.0, -2.16e-09, 2.15e-11),
    15: (-3.51953, -0.03529, -0.00114, 0.00179, -0.0003, 3e-05, 0.0, 0.0, -5.91e-10, 4.04e-12),
    16: (-0.97443, -0.05931, 0.0118, -0.00188, 0.00024, -2e-05, 0.0, 0.0, 1.3e-09, -1.24e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.09061, 1.07553, 1.5441),  # 1
    (8.98568, 0.10338, None),
    (6.40632, 0.40953, 1.5441),
    (13.27673, 0.19825, None),
    (9.557, 0.20676, 1.6869),  # 5
    (4.64051, 0.55337, None),
    (27.09219, 0.7921, 1.5441),
    (-57.36953, 0.37698, None),
    (20.1041, 0.51358, 1.6776),
    (9.81017, 0.37239, None),  # 10
    (25.61937, 0.95146, 1.5441),
    (-3.11693, 0.02675, None),
    (83.36483, 0.647, 1.6669),
    (84.1218, 0.81284, None),
    (-14.37874, 0.3173, 1.5441),  # 15
    (2.79411, 0.23786, None),
    (0.0, 0.11, None),
    (0.0, 0.58, None),  # 18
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
