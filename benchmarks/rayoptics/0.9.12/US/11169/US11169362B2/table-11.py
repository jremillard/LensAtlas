"""Miniature camera lens, 7 elements, 4.05 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.7492, -0.042889, 0.047161, -0.19335, 0.35643, -0.42013, 0.30922, -0.13398, 0.030751, -0.0028264),
    3: (-7.6514, 0.033826, -0.18203, -0.098136, 0.88128, -1.4946, 1.3443, -0.70217, 0.20058, -0.024272),
    4: (-1.3487, -0.096313, 0.10493, -0.51224, 1.4508, -2.1143, 1.8498, -0.98913, 0.29939, -0.039432),
    5: (-70.2982, -0.15348, 0.50151, -1.1861, 1.9295, -2.0631, 1.3909, -0.53817, 0.097306, -0.0041887),
    6: (3.6871, -0.21002, 0.58987, -1.479, 2.8072, -3.636, 3.0546, -1.5638, 0.43496, -0.049704),
    7: (-0.6175, -0.059768, 0.07853, 0.11554, -0.74078, 1.8569, -2.6441, 2.1996, -0.9845, 0.1826),
    8: (-87.1178, -0.088565, 0.33229, -1.7354, 5.2165, -9.8748, 11.873, -8.8072, 3.6846, -0.66288),
    9: (-45.0175, -0.19625, 0.52673, -2.1109, 5.3058, -8.6489, 8.9047, -5.5457, 1.9006, -0.27351),
    10: (59.298, -0.24885, 0.55945, -1.9703, 4.7594, -7.3882, 7.1497, -4.1559, 1.3251, -0.17839),
    11: (20.6452, -0.14935, 0.052049, -0.20983, 0.66192, -1.0026, 0.85151, -0.41939, 0.112, -0.012508),
    12: (28.1486, 0.019567, -0.19625, 0.068001, 0.10313, -0.14513, 0.085535, -0.031146, 0.0075521, -0.00089247),
    13: (-6.8832, 0.11604, -0.25499, 0.14976, -0.034145, 0.0076047, -0.0052307, 0.0020416, -0.00034808, 2.1976e-05),
    14: (-1.294, -0.072645, -0.24346, 0.32011, -0.17011, 0.051237, -0.0094885, 0.0010769, -6.9073e-05, 1.9247e-06),
    15: (-6.7017, -0.19727, 0.12241, -0.05367, 0.018386, -0.0050486, 0.0010186, -0.00013555, 1.0403e-05, -3.444e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0261, None),  # 1
    (1.9432, 0.3022, 1.54),
    (1.5794, 0.0361, None),
    (1.5052, 0.7803, 1.55),
    (169.7381, 0.0301, None),  # 5
    (4.9654, 0.2985, 1.67),
    (2.5435, 0.327, None),
    (24.9739, 0.4061, 1.55),
    (40.0343, 0.1097, None),
    (126.2881, 0.3575, 1.67),  # 10
    (-380.0393, 0.2104, None),
    (21.0474, 0.5537, 1.55),
    (-1.7459, 0.3008, None),
    (-3.2287, 0.3, 1.54),
    (1.7474, 0.605, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.1636, None),  # 17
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
