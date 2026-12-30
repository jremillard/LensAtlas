"""Miniature camera lens, 4 elements, 2.72 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.9857, -0.20401, 2.4438, -25.724, 158.54, -615.54, 1505.1, -2252.4, 1882.5, -674.78),
    2: (8.3284, 0.0043049, -1.5059, 23.124, -208.9, 1131.0, -3772.6, 7574.4, -8398.2, 3948.7),
    3: (99.0, -0.41276, 2.5446, -40.011, 320.73, -1553.1, 4499.6, -7382.0, 5879.3, -1384.3),
    4: (50.615, -0.27704, 0.77473, -5.6797, 23.376, -71.386, 163.59, -251.9, 220.8, -81.028),
    5: (-90.4861, -0.33982, 1.3402, -4.1895, 7.769, 0.8948, -31.778, 62.057, -56.424, 20.99),
    6: (-4.9218, -0.60364, 1.7394, -6.4392, 22.938, -58.905, 100.53, -102.89, 56.032, -12.429),
    7: (-4.6359, -0.83299, 0.95213, -0.798, 0.56145, -0.29263, 0.10262, -0.022618, 0.0028177, -0.00015078),
    8: (-3.6781, -0.46494, 0.55834, -0.48945, 0.29654, -0.11873, 0.029739, -0.0042531, 0.00028622, -4.6651e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1751, 0.5843, 1.55),  # 1
    (3.0507, 0.298, None),
    (-119.3581, 0.2208, 1.67),
    (6.145, 0.1273, None),
    (-4.4773, 0.4497, 1.55),  # 5
    (-1.4948, 0.4562, None),
    (1.2066, 0.3679, 1.55),
    (0.7693, 0.2976, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3483, None),  # 10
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
