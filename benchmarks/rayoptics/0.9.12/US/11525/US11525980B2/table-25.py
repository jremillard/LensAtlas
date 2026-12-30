"""Telephoto lens, 5 elements, 2.06 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-5.2898, 0.0048019, -0.00028948, 1.422e-05, -4.5175e-07, 8.2506e-09, -6.4665e-11, -1.3144e-33),
    4: (64.1935, 0.0094138, 0.0015144, -0.00083688, 0.00029209, -5.8674e-05, 6.6169e-06, -3.1001e-07),
    6: (51.9463, -0.0033958, -0.00090888, 0.00050408, -0.00028887, 8.3335e-05, -1.3157e-05, 8.0987e-07),
    7: (0.6513, -0.00022888, 2.9539e-05, -3.5361e-05, 7.216e-06, -8.4803e-07, 2.3037e-08, 9.5226e-10),
    10: (-93.0351, -0.007495, 0.00052031, -0.00026987, 6.2959e-05, -9.2725e-06, 7.5441e-07, -2.6198e-08),
    11: (-1.8607, -0.0083022, -0.00030456, 9.2044e-05, -1.4029e-05, 1.3096e-06, -6.4807e-08, 1.273e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.8501, 1.9815, 1.73),  # 1
    (6.3856, 3.8026, None),
    (-6.4011, 3.1189, 1.53),
    (21.0271, 2.8231, None),
    (0.0, 0.3002, None),  # 5
    (-20.3505, 2.1005, 1.62),
    (-4.0615, 0.9393, None),
    (8.1494, 3.8629, 1.64),
    (-6.336, 0.4847, None),
    (53.5389, 2.6433, 1.62),  # 10
    (9.8754, 0.3109, None),
    (0.0, 0.55, 1.52),
    (0.0, 0.0807, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.5013, None),  # 15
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
