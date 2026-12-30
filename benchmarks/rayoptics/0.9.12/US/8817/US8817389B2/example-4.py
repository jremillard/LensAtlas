"""Miniature camera lens, 4 elements, 4.24 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.396, -0.0010349, -0.033372, 0.029815, -0.11699, 0.016869, 0.0, 0.0),
    2: (-1.0, -0.15629, 0.061381, 0.00014497, -0.082061, 0.034773, 0.0, 0.0),
    4: (-1.0, -0.012051, 0.24071, -0.17614, 0.085465, 0.017518, 0.0, 0.0),
    5: (-10.0, 0.14376, 0.22513, -0.2094, 0.16181, 0.011102, 0.0, 0.0),
    6: (-1.2732, -0.054571, -0.14167, 0.43308, -0.51869, 0.50188, -0.34547, 0.1099),
    7: (-2.4919, -0.13836, 0.032188, 0.029626, 0.022476, -0.0088402, -0.010509, 0.0046847),
    8: (0.0, -0.036118, 0.008926, -0.00027124, -0.0017875, -0.00020505, 0.0002157, 2.5326e-06),
    9: (-14.828, -0.058863, 0.021901, -7.648, 0.0014801, -0.0001425, -7.503e-07, 7.7316e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.477, 0.564, 1.544),  # 1
    (12.628, -0.025, None),
    (0.0, 0.101, None),
    (-16.191, 0.23, 1.65),
    (9.639, 0.887, None),  # 5
    (-1.278, 0.503, 1.544),
    (-0.915, 0.05, None),
    (-16.008, 0.996, 1.535),
    (2.174, 0.8, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.499, None),  # 11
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
