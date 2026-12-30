"""Miniature camera lens, 5 elements, 5.97 mm, f/2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.1371, 0.13601, -0.06372, 0.10169, -0.12051, 0.082581, -0.022878),
    2: (68.9426, -0.028388, 0.054797, -0.06269, 0.050573, -0.02041, 0.0002688),
    3: (86.8209, -0.10467, 0.21443, -0.14238, -0.019355, 0.10904, -0.069507),
    4: (4.8473, -0.1154, 0.086389, 0.7501, -2.4571, 3.5006, -1.8879),
    5: (-78.2566, -0.15772, 0.1091, 0.030736, 0.013085, -0.016124, 0.0),
    6: (46.4141, -0.097256, 0.099548, 0.0082801, 0.01186, -0.017289, 0.0),
    7: (29.7752, -0.15951, -0.037932, 0.049498, -0.01822, 0.0068606, -0.0012788),
    8: (-7.3607, -0.052, -0.039011, 0.038016, -0.016851, 0.0035869, -0.00028651),
    9: (9.5781, 0.031443, -0.0083641, 0.00072344, -7.5065e-05, 5.3379e-05, -6.9098e-06),
    10: (40.0185, -0.055759, -0.00096986, 0.010286, -0.0035946, 0.00052707, -2.9377e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4187, 0.7662, 1.55),  # 1
    (16.0388, 0.2424, None),
    (9.6382, 0.309, 1.67),
    (2.1846, 0.4919, None),
    (23.9954, 0.34, 1.55),  # 5
    (16.2292, 1.0172, None),
    (37.3626, 0.315, 1.55),
    (4.0112, 0.2112, None),
    (-10.282, 0.8158, 1.65),
    (-23.2262, 0.0509, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.5605, None),  # 12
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
