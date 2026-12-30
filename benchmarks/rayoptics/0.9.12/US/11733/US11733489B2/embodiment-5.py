"""Infrared lens with one glass and four plastic lenses, 5 elements, 4.29 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (4.7524, 0.017757, -0.0044838, 0.00032464, 4.939e-05, -2.8722e-05, 5.5068e-06, -4.0944e-07),
    2: (-0.043877, 0.045892, 0.0052528, -0.0036077, -0.00043753, 0.0015141, -0.00041663, 2.1334e-06),
    4: (20.351, 0.007962, -0.010829, 0.012315, -0.0091609, 0.0034208, -0.00062165, 4.276e-05),
    5: (-0.6682, 0.037782, -0.020206, 0.0075468, -0.0021205, 0.00031353, -1.2523e-05, -1.2861e-06),
    6: (4.4486, -0.0076801, -0.0014553, 0.002086, -0.0014266, 0.00042637, -6.4046e-05, 4.1444e-06),
    7: (-4.5942, -0.014066, 0.013935, -0.0043365, 0.00041008, 0.0001444, -4.9883e-05, 4.8962e-06),
    8: (-8.3499, -0.00095683, 0.0021021, -0.00012226, -5.0384e-05, 0.0, 0.0, 0.0),
    9: (0.78071, -0.0026076, -0.00087479, 0.0004089, -4.1108e-05, 0.0, 0.0, 0.0),
    10: (-65.537, -0.0253, 0.00015776, 9.3293e-05, 0.00013285, -7.4365e-06, -2.4785e-06, 2.5995e-07),
    11: (116.68, -0.004375, -0.00087066, 0.0005888, -7.7744e-05, 2.8849e-06, 7.9615e-07, -1.2012e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.596, 0.866, 1.5367),  # 1
    (1.832, 1.29, None),
    (0.0, 0.058, None),
    (10.361, 2.063, 1.5367),
    (-1.917, 0.036, None),  # 5
    (6.641, 1.215, 1.6234),
    (1.918, 0.525, None),
    (5.543, 2.026, 1.6841),
    (-4.446, 0.035, None),
    (-11.235, 0.67, 1.6234),  # 10
    (25.732, 0.974, None),
    (0.0, 0.3, 1.51),
    (0.0, 2.35, None),  # 13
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
