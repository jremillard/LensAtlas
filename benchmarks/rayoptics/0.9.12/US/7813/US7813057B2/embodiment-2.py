"""Miniature camera lens, 4 elements, 3.22 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.171633, -0.0384111, 0.195153, -0.711421, 1.36482, -1.33157, 0.467451),
    2: (1.2817, -0.0515186, 0.459128, -1.99528, 4.39271, -5.31988, 2.73314),
    4: (2.72344, -0.143445, 0.0737619, 1.03776, -4.32757, 9.26894, -4.56111),
    5: (4.79731, -0.356273, 0.47109, -0.159042, -0.297974, 0.982198, -0.357802),
    6: (-0.280787, -0.346225, 0.0586214, 0.0894395, -0.111329, 0.0490419, -0.00780245),
    7: (-0.896741, -0.251384, 0.0855958, -0.00465987, -0.0149614, 0.00588582, -0.000758661),
    8: (-5.08919, -0.369495, 0.312299, -0.163477, 0.0463038, -0.00644879, 0.000361347),
    9: (-4.0413, -0.306285, 0.219303, -0.10314, 0.0251586, -0.00292546, 0.000139728),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.25649, 0.545, 1.544),  # 1
    (3.9003, 0.114, None),
    (0.0, 0.555, None),
    (-1.48549, 0.312, 1.632),
    (-2.25349, 0.268, None),  # 5
    (1.42408, 0.4, 1.544),
    (1.43293, 0.258, None),
    (1.36627, 0.463, 1.544),
    (1.28616, 0.124, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.529, None),  # 11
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
