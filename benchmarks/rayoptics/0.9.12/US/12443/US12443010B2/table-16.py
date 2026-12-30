"""Wide-angle lens, 7 elements, 2.255 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00079913, 8.4205e-06, -3.7147e-07, -3.5378e-08, 1.4341e-09),
    4: (0.0, 0.00033306, -0.00014039, 5.5337e-05, 3.5982e-06, -6.1855e-17),
    5: (0.0, 0.00047999, 0.00025703, -5.0903e-06, -2.3229e-06, 1.4893e-07),
    6: (-100.0, -0.0018793, -2.6011e-05, 6.4443e-05, -1.19e-05, 6.9342e-07),
    10: (0.0, -0.004051, -3.0595e-06, 0.00021935, -5.4714e-05, 4.9476e-06),
    11: (0.0, -0.018189, 0.00076887, -0.00014109, 0.00014911, -1.3697e-05),
    12: (0.0, -0.0096677, 0.0016647, -0.00019979, 1.7899e-05, -1.0813e-06),
    13: (-7.3684, -0.0011782, 0.00012124, -2.878e-05, 2.646e-06, -6.867e-08),
    14: (0.0, 0.0015256, -7.9888e-06, -3.8422e-06, 2.9943e-08, 1.7237e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.3783, 1.457, 1.82),  # 1
    (5.7559, 3.3385, None),
    (24.1543, 0.8742, 1.54),
    (2.6455, 2.2693, None),
    (-4.8786, 1.2289, 1.54),  # 5
    (-137.3179, 0.1011, None),
    (5.5695, 2.3029, 1.92),
    (15.0, 0.1457, None),
    (0.0, 0.2173, None),
    (4.4565, 3.0597, 1.54),  # 10
    (-2.2998, 0.8451, 1.64),
    (18.561, 0.6702, None),
    (4.6118, 3.458, 1.59),
    (-5.5551, 0.1457, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 1.8423, None),
    (0.0, 0.4, 1.52),
    (0.0, 2.737513, None),  # 18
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
