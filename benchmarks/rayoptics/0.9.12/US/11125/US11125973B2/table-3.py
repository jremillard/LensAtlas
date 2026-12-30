"""Miniature camera lens, 4 elements, 2.94 mm, f/0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.5908, -0.02889, 0.04367, -0.06635, 0.05756, -0.02734, 0.0063, -0.00059),
    2: (-2.613, -0.07813, 0.02221, 0.02286, -0.01587, 0.00244, 0.00017, -6e-05),
    3: (-5.692, 0.00374, -0.156, 0.1348, -0.05344, 0.01445, -0.00278, 0.00025),
    4: (-1.129, 0.02072, -0.1892, 0.1072, -0.00916, -0.0138, 0.00597, -0.00078),
    5: (92.09, 0.221, -0.2297, 0.1671, -0.09016, 0.02971, -0.00407, -3e-05),
    6: (-22.67, -0.00272, -0.06494, 0.1875, -0.203, 0.1096, -0.0289, 0.00294),
    7: (-0.9848, -0.04975, -0.04395, 0.0088, 0.00184, -0.00045, -1.7e-06, -1.7e-14),
    8: (-0.8566, 0.01756, -0.1262, 0.06884, -0.02031, 0.00356, -0.00034, 1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.205, 0.72, 1.6174),  # 1
    (2.0, 0.254, None),
    (1.674, 0.549, 1.5354),
    (2.527, 0.428, None),
    (84.0, 0.658, 1.5354),  # 5
    (-2.795, 0.1, None),
    (1.22, 0.517, 1.5354),
    (1.249, 0.675, None),
    (0.0, 0.221, 1.5084),
    (0.0, 0.512, None),  # 10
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
