"""Miniature camera lens, 5 elements, 2.705 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.614651, -0.0229763, -0.0996599, 0.201278, 0.0626564, -1.04099, 0.656942, 0.406723),
    2: (-10.1947, 0.112813, 0.0482773, -0.575762, 0.424667, 0.0, 0.0, 0.0),
    4: (-64.3059, 0.0379871, 0.655759, -2.09134, 1.98788, -0.267839, 0.0, 0.0),
    5: (-6.95577, 0.0411617, 0.534889, -1.25159, 0.56654, 1.52614, -2.08532, 0.723775),
    6: (-64.0861, -0.145374, 0.156716, -0.00731959, 0.291793, 0.534039, -0.50984, -0.0811985),
    7: (1.31796, -0.126255, -0.000149662, -0.176801, 0.212939, 0.450804, -0.338145, 0.557866),
    8: (0.0, 0.0026151, -0.0192567, 0.0453813, -0.152941, -0.00040168, 0.0763292, -0.00379447),
    9: (-3.85077, -0.177657, 0.300274, -0.150293, 0.0050068, 0.0211035, -0.00254587, -0.00353596),
    10: (0.0, -0.128122, 0.0395387, 0.00270178, -0.00141665, -5.22446e-05, 4.54774e-05, -2.29767e-05),
    11: (-7.97329, -0.119704, 0.0471374, -0.0169479, 0.00272905, -0.00013164, -2.17543e-06, 7.96183e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.64534, 0.412, 1.544),  # 1
    (-4.36832, 0.02, None),
    (0.0, 0.02, None),
    (3.75734, 0.25, 1.636),
    (1.24618, 0.193, None),  # 5
    (4.83745, 0.341, 1.544),
    (-11.62055, 0.374, None),
    (-2.83375, 0.522, 1.544),
    (-0.77039, 0.269, None),
    (-10.32207, 0.282, 1.582),  # 10
    (0.9392, 0.392, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.251, None),  # 13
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
