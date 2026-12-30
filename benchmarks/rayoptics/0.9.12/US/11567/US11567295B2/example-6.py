"""Miniature camera lens, 7 elements, 2.36 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-31.4584, 0.023646, -0.0043779, 0.0010025, -0.00016326, 1.8522e-05, -1.246e-06, 3.5064e-08),
    4: (37.4917, 0.033998, -0.0048003, 0.0027339, -0.0010697, 0.00033975, -5.7373e-05, 3.4741e-06),
    7: (-4.3107, -0.020887, -0.12809, 0.58057, -1.8105, 3.0302, -2.6713, 0.94607),
    8: (-1.9398, -0.079458, 0.083445, -0.21549, 0.26219, -0.21697, 0.10507, -0.02483),
    9: (99.99, -0.067415, 0.13182, -0.25531, 0.29391, -0.20579, 0.081274, -0.013587),
    10: (-7.0581, 0.012438, 0.029412, -0.044057, 0.033828, -0.014741, 0.003323, -0.00028092),
    11: (-57.3824, 0.01809, -0.048689, 0.05352, -0.03154, 0.010681, -0.0019226, 0.00011981),
    12: (-5.6645, -0.061669, 0.015629, -0.022107, 0.030731, -0.01364, 0.0025241, -0.00017116),
    13: (-38.1675, -0.20421, -0.015988, 0.067432, -0.027104, 0.0049756, -0.00045125, 1.6412e-05),
    14: (-4.2324, -0.16656, 0.081705, -0.028464, 0.0066871, -0.00098937, 8.1868e-05, -2.8667e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.95, 1.64),  # 1
    (3.3979, 1.3079, None),
    (-14.7955, 1.2163, 1.55),
    (14.7133, 0.5044, None),
    (5.1469, 2.9535, 1.81),  # 5
    (-6.1642, 0.4215, None),
    (5.983, 0.8455, 1.55),
    (-2.2498, 0.035, None),
    (-65.7978, 0.37, 1.67),
    (2.8209, 0.5445, None),  # 10
    (-68.7555, 0.83, 1.55),
    (-2.1737, 0.1359, None),
    (3.0029, 0.3779, 1.55),
    (1.1932, 0.2316, None),
    (0.0, 0.21, 1.53),  # 15
    (0.0, 1.0673, None),  # 16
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
