"""Projection zoom lens, 17 elements, 1 to 2.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d26, d32
    1: (0.556, 2.564, 0.216, 0.525, 0.021, 0.002919357),
    2: (0.206, 1.477, 1.077, 0.187, 0.934, -0.007319673),
    3: (0.177, 0.037, 1.426, 0.168, 2.074, -0.02710726),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.8259, -0.00957258, 0.38347, -0.232984, -0.00222317, 0.0450008, 0.00414162, -0.00872077, -0.00253071, 0.00268364, -0.000282519),
    2: (-2.24103, -0.00340605, 0.313404, -0.19272, -0.0087929, 0.0176288, 0.00890924, 0.000527592, -0.0023215, -0.000885631, 0.000416303),
    17: (0.0, 0.0, -0.135166, 0.0, -0.126873, 0.0, -0.167517, 0.0, 0.179226, 0.0, 0.0),
    18: (0.0, 0.0, -0.0730848, 0.0, -0.0697596, 0.0, -0.199401, 0.0, 0.148971, 0.0, 0.0),
    27: (0.0, 0.0, -0.109369, 0.000338263, 0.0484136, -0.0104148, -0.00535689, 0.0109867, -0.0071461, 0.0, 0.0),
    28: (0.0, 0.0, -0.0954722, 0.0132362, 0.0268614, 0.00950946, -0.00436643, -0.00739309, 0.00255718, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d16, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (-2.414, 0.239, 1.491),  # 1
        (-2.64, 0.132, None),
        (0.0, 0.114, 1.8081),
        (4.23, 0.096, 1.618),
        (1.294, 0.637, None),  # 5
        (-2.468, 0.081, 1.497),
        (4.357, d7, None),
        (4.284, 0.319, 1.699),
        (-5.456, 0.01, None),
        (13.163, 0.142, 1.7552),  # 10
        (-20.697, d11, None),
        (2.841, 0.209, 1.6129),
        (-2.147, 0.06, 1.8052),
        (-4.29, d14, None),
        (-2.121, 0.055, 1.804),  # 15
        (7.367, d16, None),
        (-5.251, 0.224, 1.5686),
        (-1.405, 0.01, None),
        (122.071, 0.064, 1.804),
        (1.883, 0.378, 1.497),  # 20
        (-1.403, 0.038, None),
        (-1.203, 0.072, 1.8061),
        (2.924, 0.383, 1.497),
        (-2.159, 0.01, None),
        (8.147, 0.534, 1.497),  # 25
        (-1.477, d26, None),
        (-3.22, 0.168, 1.491),
        (-6.45, 0.01, None),
        (-5.19, 0.193, 1.8052),
        (-2.631, 2.276, None),  # 30
        (0.0, 1.717, 1.5163),
        (0.0, d32, None),  # 32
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
