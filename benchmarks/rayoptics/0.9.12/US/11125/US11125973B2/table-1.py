"""Miniature camera lens, 4 elements, 2.9 mm, f/0.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.4962, -0.02765, 0.04327, -0.06624, 0.05756, -0.02737, 0.00629, -0.00059),
    2: (-2.619, -0.0787, 0.02187, 0.02268, -0.01586, 0.00248, 0.00018, -7e-05),
    3: (-6.344, 0.00103, -0.1551, 0.1348, -0.05344, 0.01445, -0.00278, 0.00025),
    4: (-0.5508, 0.02536, -0.1899, 0.1069, -0.00916, -0.0138, 0.00597, -0.00078),
    5: (92.09, 0.2194, -0.2318, 0.1677, -0.08951, 0.02954, -0.00407, -3e-05),
    6: (-21.43, -0.01058, -0.06557, 0.1884, -0.2026, 0.1095, -0.0289, 0.00294),
    7: (-0.9737, -0.04776, -0.04548, 0.00893, 0.00183, -0.00045, -1.7e-06, -1.7e-14),
    8: (-1.589, 0.06506, -0.1328, 0.06991, -0.02038, 0.00356, -0.00034, 1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.219, 0.72, 1.6174),  # 1
    (2.0, 0.228, None),
    (1.739, 0.59, 1.5354),
    (2.691, 0.394, None),
    (84.0, 0.69, 1.5354),  # 5
    (-2.677, 0.1, None),
    (1.22, 0.513, 1.5354),
    (1.246, 0.665, None),
    (0.0, 0.221, 1.5084),
    (0.0, 0.511, None),  # 10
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
